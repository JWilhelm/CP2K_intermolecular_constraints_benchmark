#!/usr/bin/env python3
"""Write all CP2K inputs of the test set "constraints between molecules together with constraints inside molecules" to inputs/.

Every system in systems() is written for every ensemble in ENSEMBLES; each input is run on 1 and 2 MPI ranks (run_all.sh).
Names: <constraints inside the molecules>_<constraint between molecules>[_across|_one_list].
  no ending   the molecules of the constraint are the nearest periodic images of each other in the coordinates of the input
  _across     the same system, some of these molecules translated by a cell vector (they are on different sides of the cell boundary)
  _one_list   the same system, every distance constrained with its own COLLECTIVE section with INTERMOLECULAR
Usage: python3 make_inputs.py
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = 50
TIMESTEP = 0.5  # fs
ENSEMBLES = ["NVE", "NVT", "NPT_I", "NPT_F"]
D_OH, D_HH = 1.0, 2.0 * math.sin(math.radians(109.47 / 2.0))  # rigid water (SPC/E), angstrom
D_NH, D_HH_NH3 = 1.02, 1.666  # rigid ammonia, angstrom
WATER_PAIRS = {(0, 1): D_OH, (0, 2): D_OH, (1, 2): D_HH}
AMMONIA_PAIRS = {(0, 1): D_NH, (0, 2): D_NH, (0, 3): D_NH, (1, 2): D_HH_NH3, (1, 3): D_HH_NH3, (2, 3): D_HH_NH3}
WATER_BOX, AMMONIA_BOX = 9.865, 13.858  # angstrom


def make_rigid(molecule, pairs):
    """Move the atoms of a molecule along the interatomic distances until all distances are right."""
    for _ in range(5000):
        for (i, j), d in pairs.items():
            r = math.dist(molecule[i], molecule[j])
            for k in range(3):
                shift = 0.5 * (r - d) / r * (molecule[i][k] - molecule[j][k])
                molecule[i][k] -= shift
                molecule[j][k] += shift


def water_molecules():
    lines = open(os.path.join(HERE, "start_structures", "water_32.xyz")).read().split("\n")[2:98]
    atoms = [[float(x) for x in l.split()[1:4]] for l in lines]
    molecules = [atoms[i:i + 3] for i in range(0, 96, 3)]
    for molecule in molecules:
        make_rigid(molecule, WATER_PAIRS)
    return molecules


def ammonia_molecules():
    lines = [l for l in open(os.path.join(HERE, "start_structures", "NH3.pdb")) if l.startswith("ATOM")]
    atoms = [[float(l[30 + 8 * k:38 + 8 * k]) for k in range(3)] for l in lines]
    molecules = [atoms[i:i + 4] for i in range(0, len(atoms), 4)]
    for molecule in molecules:
        make_rigid(molecule, AMMONIA_PAIRS)
    return molecules


def translate_to_nearest_image(molecules, chain, box):
    """Translate each molecule of the chain by cell vectors so that its first atom is nearest to the one before; True if one moved."""
    moved = False
    for previous, current in zip(chain, chain[1:]):
        for k in range(3):
            n = round((molecules[current][0][k] - molecules[previous][0][k]) / box)
            moved = moved or n != 0
            for atom in molecules[current]:
                atom[k] -= n * box
    return moved


def neighbour_across_boundary(molecules, box, first, exclude=()):
    """The molecule closest to `first` whose nearest image is not the one in the coordinates."""
    def nearest(m):
        d = [a - b for a, b in zip(molecules[m][0], molecules[first][0])]
        return math.sqrt(sum((x - box * round(x / box)) ** 2 for x in d)), any(round(x / box) for x in d)
    candidates = [(nearest(m)[0], m) for m in range(len(molecules)) if m != first and m not in exclude and nearest(m)[1]]
    return min(candidates)[1]


class System:
    """Coordinates, force field and constraints of one system."""

    def __init__(self, solvent, chain_length, ions=False, across=False):
        self.ammonia = solvent == "ammonia"
        self.box = AMMONIA_BOX if self.ammonia else WATER_BOX
        self.molecules = ammonia_molecules() if self.ammonia else water_molecules()
        self.names = [("N", "H", "H", "H") if self.ammonia else ("O", "H", "H")] * len(self.molecules)
        chain = [2]
        while len(chain) < chain_length:
            chain.append(neighbour_across_boundary(self.molecules, self.box, chain[-1], chain))
        if not across:
            translate_to_nearest_image(self.molecules, chain, self.box)
        if ions:  # the first two molecules of the chain are replaced by a K+ and a F- ion at the end of the list
            positions = [self.molecules[m][0] for m in chain[:2]]
            self.molecules = [m for i, m in enumerate(self.molecules) if i not in chain[:2]]
            self.names = self.names[:len(self.molecules)] + [("K",), ("F",)]
            self.molecules += [[p] for p in positions]
            chain = [len(self.molecules) - 2, len(self.molecules) - 1]
        first = [1]
        for molecule in self.molecules:
            first.append(first[-1] + len(molecule))
        self.first_atoms = first[:-1]
        self.chain_atoms = [self.first_atoms[m] for m in chain]
        self.chain_molecules = [list(range(self.first_atoms[m], self.first_atoms[m] + len(self.molecules[m]))) for m in chain]
        self.k_bond, self.k_bend = 0.0, 0.0
        self.constraints, self.colvars = "", []

    # constraints inside every molecule
    def hbonds(self):
        self.constraints += "    &HBONDS\n      ATOM_TYPE O\n      TARGETS [angstrom] %.10f\n    &END HBONDS\n" % D_OH
        self.k_bend = 37.95

    def g3x3(self):
        self.constraints += "    &G3X3\n      ATOMS 1 2 3\n      DISTANCES [angstrom] %.10f %.10f %.10f\n      MOLECULE 1\n    &END G3X3\n" % (
            D_OH, D_OH, D_HH)

    def g4x6(self):
        self.constraints += "    &G4X6\n      ATOMS 1 2 3 4\n      DISTANCES [angstrom] %s\n      MOLECULE 1\n    &END G4X6\n" % (
            " ".join("%.10f" % d for d in AMMONIA_PAIRS.values()))

    def flexible(self):
        self.k_bond, self.k_bend = 529.6, 37.95

    # constraints with a collective variable
    def collective(self, colvar, where="INTERMOLECULAR"):
        self.colvars.append(colvar)
        self.constraints += "    &COLLECTIVE\n      COLVAR %d\n      %s\n    &END COLLECTIVE\n" % (len(self.colvars), where)

    def distance(self, i, j, where="INTERMOLECULAR"):
        self.collective("      &DISTANCE\n        ATOMS %d %d\n      &END DISTANCE\n" % (i, j), where)

    def distances_inside_molecules(self, pairs):
        """The distances of HBONDS, G3X3 or G4X6 as COLLECTIVE constraints of the molecule kind."""
        for i, j in pairs:
            self.distance(i + 1, j + 1, "MOLECULE 1")

    def distances_one_list(self, pairs):
        """The same distances for every molecule on its own, INTERMOLECULAR."""
        for first, molecule in zip(self.first_atoms, self.molecules):
            if len(molecule) > 1:
                for i, j in pairs:
                    self.distance(first + i, first + j)

    def between(self, kind):
        """The constraint between the molecules of the chain."""
        a = self.chain_atoms
        if kind == "distance":
            self.distance(a[0], a[1])
        elif kind == "distance_z":
            self.collective("      &DISTANCE\n        ATOMS %d %d\n        AXIS Z\n      &END DISTANCE\n" % (a[0], a[1]))
        elif kind == "centres_of_mass":
            points = "".join("        &POINT\n          ATOMS %s\n          TYPE GEO_CENTER\n          WEIGHTS %s\n        &END POINT\n" % (
                " ".join(map(str, atoms)), " ".join("%.8f" % (m / 18.01528) for m in (15.9994, 1.00794, 1.00794)))
                for atoms in self.chain_molecules[:2])
            self.collective("      &DISTANCE\n        ATOMS 1 2\n%s      &END DISTANCE\n" % points)
        elif kind == "two_distances":
            self.distance(a[0], a[1])
            self.distance(a[1], a[2])
        elif kind == "distance_difference":
            self.collective("      &DISTANCE_FUNCTION\n        ATOMS %d %d %d %d\n        COEFFICIENT -1.0\n      &END DISTANCE_FUNCTION\n" % (
                a[0], a[1], a[1], a[2]))
        elif kind == "angle":
            self.collective("      &ANGLE\n        ATOMS %d %d %d\n      &END ANGLE\n" % tuple(a[:3]))
        elif kind == "torsion":
            self.collective("      &TORSION\n        ATOMS %d %d %d %d\n      &END TORSION\n" % tuple(a[:4]))
        elif kind == "g3x3":
            r = [self.molecules[self.first_atoms.index(i)][0] for i in a[:3]]
            self.constraints += "    &G3X3\n      ATOMS %d %d %d\n      DISTANCES [angstrom] %.10f %.10f %.10f\n      INTERMOLECULAR\n    &END G3X3\n" % (
                *a[:3], math.dist(r[0], r[1]), math.dist(r[0], r[2]), math.dist(r[1], r[2]))
        else:
            raise ValueError(kind)

    def force_field(self):
        centre = "N" if self.ammonia else "O"
        lennard_jones = {"O": (78.198, 3.166), "N": (100.64, 3.2963), "K": (216.24, 2.838), "F": (1.69, 4.0225)}  # K, angstrom
        charges = {"O": -0.8476, "N": -1.14, "H": 0.38 if self.ammonia else 0.4238, "K": 1.0, "F": -1.0}
        kinds = [k for k in ("O", "N", "H", "K", "F") if any(k in names for names in self.names)]
        text = "  &MM\n    &FORCEFIELD\n      &BEND\n        ATOMS H %s H\n        K [kcalmol*rad^-2] %.2f\n        THETA0 [deg] 109.47\n      &END BEND\n" % (centre, self.k_bend)
        text += "      &BOND\n        ATOMS %s H\n        K [kcalmol*angstrom^-2] %.1f\n        R0 [angstrom] 1.0\n      &END BOND\n" % (centre, self.k_bond)
        for kind in kinds:
            text += "      &CHARGE\n        ATOM %s\n        CHARGE %s\n      &END CHARGE\n" % (kind, charges[kind])
        text += "      &NONBONDED\n"
        for i, a in enumerate(kinds):
            for b in kinds[i:]:
                eps, sigma = 0.0, 3.0  # H: only charges
                if "H" not in (a, b):
                    eps = math.sqrt(lennard_jones[a][0] * lennard_jones[b][0])
                    sigma = 0.5 * (lennard_jones[a][1] + lennard_jones[b][1])
                elif self.ammonia:
                    eps, sigma = (48.27, 1.8482) if centre in (a, b) else (23.15, 0.4)
                text += "        &LENNARD-JONES\n          ATOMS %s %s\n          EPSILON [K_e] %.3f\n          RCUT [angstrom] 4.9\n          SIGMA [angstrom] %.4f\n        &END LENNARD-JONES\n" % (a, b, eps, sigma)
        return text + ("      &END NONBONDED\n    &END FORCEFIELD\n    &POISSON\n      &EWALD\n        ALPHA [angstrom^-1] 0.6\n        EWALD_TYPE SPME\n"
                       "        GMAX 24\n        O_SPLINE 6\n      &END EWALD\n    &END POISSON\n  &END MM\n")

    def subsys(self):
        text = "  &SUBSYS\n    &CELL\n      ABC %s %s %s\n    &END CELL\n" % (self.box, self.box, self.box)
        text += "".join("    &COLVAR\n%s    &END COLVAR\n" % c for c in self.colvars) + "    &COORD\n"
        for names, molecule in zip(self.names, self.molecules):
            label = {3: "H2O", 4: "NH3"}.get(len(molecule), names[0] + "ION")
            for name, r in zip(names, molecule):
                text += "      %s %18.12f %18.12f %18.12f %s\n" % (name, *r, label)
        text += "    &END COORD\n"
        ions = [str(first) for first, molecule in zip(self.first_atoms, self.molecules) if len(molecule) == 1]
        if ions:  # otherwise CP2K looks for chemical bonds between an ion and the water around it
            text += "    &TOPOLOGY\n      &GENERATE\n        &ISOLATED_ATOMS\n          LIST %s\n        &END ISOLATED_ATOMS\n      &END GENERATE\n    &END TOPOLOGY\n" % " ".join(ions)
        return text + "  &END SUBSYS\n"


def systems():
    result = {}

    def add(name, solvent, inside, between=None, chain_length=2, ions=False, across=False):
        s = System(solvent, chain_length, ions, across)
        inside(s)
        if between:
            s.between(between)
        result[name] = s

    pairs = {"hbonds": [(0, 1), (0, 2)], "g3x3": list(WATER_PAIRS), "g4x6": list(AMMONIA_PAIRS)}
    solvent = {"flexible": "water", "hbonds": "water", "g3x3": "water", "g4x6": "ammonia"}

    def one_list(kind):
        def constrain(s):
            s.k_bend = 37.95 if kind == "hbonds" else 0.0
            s.distances_one_list(pairs[kind])
        return constrain

    def three_distances(kind):
        return lambda s: s.distances_inside_molecules(pairs[kind])

    # no constraint between molecules
    for kind in solvent:
        add(kind, solvent[kind], getattr(System, kind))
    add("g3x3_as_3_collective", "water", three_distances("g3x3"))
    add("g4x6_as_6_collective", "ammonia", three_distances("g4x6"))
    for kind in ("hbonds", "g3x3"):
        add(kind + "_ions", "water", getattr(System, kind), ions=True)
    # distance between two molecules, or between two ions in water
    for kind in solvent:
        add(kind + "_distance", solvent[kind], getattr(System, kind), "distance")
        add(kind + "_distance_across", solvent[kind], getattr(System, kind), "distance", across=True)
        if kind in pairs:
            add(kind + "_distance_one_list", solvent[kind], one_list(kind), "distance")
    for kind in ("hbonds", "g3x3"):
        add(kind + "_ions_distance", "water", getattr(System, kind), "distance", ions=True)
        add(kind + "_ions_distance_across", "water", getattr(System, kind), "distance", ions=True, across=True)
        add(kind + "_ions_distance_one_list", "water", one_list(kind), "distance", ions=True)
    # other collective variables between molecules
    for between, length in (("distance_z", 2), ("centres_of_mass", 2), ("two_distances", 3), ("distance_difference", 3), ("angle", 3), ("torsion", 4)):
        add("hbonds_" + between, "water", System.hbonds, between, length)
        add("hbonds_" + between + "_across", "water", System.hbonds, between, length, across=True)
        add("hbonds_" + between + "_one_list", "water", one_list("hbonds"), between, length)
    # three molecules held together by G3X3 with INTERMOLECULAR
    add("hbonds_g3x3", "water", System.hbonds, "g3x3", 3)
    add("g3x3_g3x3", "water", System.g3x3, "g3x3", 3)
    return result


def md_section(ensemble):
    text = "  &MD\n    ENSEMBLE %s\n    STEPS %d\n    TEMPERATURE 300.0\n    TIMESTEP %s\n" % (ensemble, STEPS, TIMESTEP)
    if ensemble.startswith("NPT"):
        text += "    &BAROSTAT\n      PRESSURE 2000.0\n      TIMECON 300\n    &END BAROSTAT\n"
    if ensemble != "NVE":
        text += "    &THERMOSTAT\n      REGION GLOBAL\n      &NOSE\n        TIMECON 100\n      &END NOSE\n    &END THERMOSTAT\n"
    return text + "  &END MD\n"


def print_key(name):
    return "    &%s\n      &EACH\n        MD 1\n      &END EACH\n    &END %s\n" % (name, name)


def main():
    os.makedirs(os.path.join(HERE, "inputs"), exist_ok=True)
    cases = []
    for name, s in systems().items():
        for ensemble in ENSEMBLES:
            case = "%s__%s" % (name, ensemble)
            cases.append(case)
            text = "&GLOBAL\n  PRINT_LEVEL LOW\n  PROJECT %s\n  RUN_TYPE MD\n&END GLOBAL\n\n&MOTION\n" % case
            if s.constraints:
                text += "  &CONSTRAINT\n    SHAKE_TOLERANCE 1.0E-10\n%s  &END CONSTRAINT\n" % s.constraints
            text += md_section(ensemble) + "  &PRINT\n" + print_key("CELL") + print_key("STRESS")
            text += "    &RESTART OFF\n    &END RESTART\n    &RESTART_HISTORY OFF\n    &END RESTART_HISTORY\n"
            text += print_key("TRAJECTORY") + "  &END PRINT\n&END MOTION\n\n"
            text += "&FORCE_EVAL\n  METHOD FIST\n  STRESS_TENSOR ANALYTICAL\n" + s.force_field() + s.subsys() + "&END FORCE_EVAL\n"
            open(os.path.join(HERE, "inputs", case + ".inp"), "w").write(text)
    open(os.path.join(HERE, "inputs", "cases.txt"), "w").write("\n".join(cases) + "\n")
    print(len(cases), "inputs")


if __name__ == "__main__":
    main()
