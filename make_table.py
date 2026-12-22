#!/usr/bin/env python3
"""Check every run of the test set and write table_of_all_test_cases.md.

Usage: python3 make_table.py [labels of the calculations; default: all four]
A run is right when
  1. it does all 50 MD steps and all numbers are finite;
  2. every constrained distance, angle, ... is within MAX_ERROR (angstrom or rad) of its value in the start structure in every step;
  3. the conserved quantity changes at most CONTROL_FACTOR times as much as in the run without the constraint between molecules
     (maximum change relative to the first step, from the calculations with all fixes);
  4. on 2 MPI ranks it agrees with the run on 1 rank (positions, conserved quantity, pressure, volume);
  5. it agrees with the same system in another form, where there is one (see reference), run with the same CP2K on 1 rank:
     all distances in one list, or molecules not translated by a cell vector. NVE and NVT: positions, conserved quantity and
     pressure; NPT: conserved quantity, volume, pressure.
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = 50
MAX_ERROR = 1.0e-6  # angstrom or rad
CONTROL_FACTOR = 5.0
MAX_POSITION = 1.0e-5  # angstrom, two runs that have to agree
MAX_ENERGY = 1.0e-6  # hartree
MAX_PRESSURE = 1.0  # bar
MAX_VOLUME = 1.0e-3  # angstrom^3


def cases_in_input():
    return open(os.path.join(HERE, "inputs", "cases.txt")).read().split()


def table(path):
    return [[float(x) for x in l.split()] for l in open(path) if l.strip() and not l.startswith("#")]


def frames(path):
    lines = open(path).read().split("\n")
    n = int(lines[0])
    return [[[float(x) for x in l.split()[1:4]] for l in lines[i + 2:i + 2 + n]] for i in range(0, len(lines) - n - 1, n + 2)]


def read_run(case, label, ranks):
    base = os.path.join(HERE, "outputs_%s_np%d" % (label, ranks), case)
    code = open(base + ".exit").read().split()[0]
    if code != "0":
        text = "".join(open(p, errors="replace").read() for p in (base + ".out", base + ".stdout") if os.path.exists(p))
        if code == "124":
            return "hangs"
        for word, name in (("constraints cannot be fulfilled", "stops: constraints cannot be fulfilled"), ("contradict", "stops: contradiction"),
                           ("abnormal value", "stops: energy is NaN"), ("NaN", "stops: NaN"), ("DO NOT match", "stops: atoms DO NOT match"),
                           ("diagonalisation", "stops: diagonalisation of the cell"), ("close atomic contacts", "stops: atoms too close")):
            if word in text:
                return name
        return "stops: exit code " + code
    energy = [row[5] for row in table(base + "-1.ener")]
    cell = [[row[2:5], row[5:8], row[8:11]] for row in table(base + "-1.cell")]
    volume = [row[11] for row in table(base + "-1.cell")]
    pressure = [(row[2] + row[6] + row[10]) / 3.0 for row in table(base + "-1.stress")]
    if len(energy) != STEPS + 1 or not all(math.isfinite(x) for x in energy + pressure):
        return "no finite numbers"
    return {"energy": energy, "pos": frames(base + "-pos-1.xyz"), "cell": cell, "volume": volume, "pressure": pressure}


def constraints(case):
    """Constrained quantities of the input: list of (kind, atoms, weights, extra)."""
    text = open(os.path.join(HERE, "inputs", case + ".inp")).read()
    names = re.findall(r"^      ([A-Z]) +-?\d+\.\d{12}.* (\w+)$", text, re.M)
    solvent = names[0][1]
    size = 4 if solvent == "NH3" else 3
    first = [i for i in range(0, len(names), size) if names[i][1] == solvent]
    result = []
    for section in re.findall(r"&G(?:3X3|4X6)\n(.*?)&END G", text, re.S):
        atoms = [int(a) - 1 for a in re.search(r"ATOMS (.*)", section).group(1).split()]
        for shift in [0] if "INTERMOLECULAR" in section else first:
            result += [("distance", (atoms[i] + shift, atoms[j] + shift)) for i in range(len(atoms)) for j in range(i + 1, len(atoms))]
    if "&HBONDS" in text:
        result += [("distance", (o, o + k)) for o in first for k in (1, 2)]
    colvars = re.findall(r"&COLVAR\n(.*?)&END COLVAR", text, re.S)
    for section in re.findall(r"&COLLECTIVE\n(.*?)&END COLLECTIVE", text, re.S):
        colvar = colvars[int(re.search(r"COLVAR (\d+)", section).group(1)) - 1]
        kind = re.search(r"&(\w+)", colvar).group(1).lower()
        points = re.findall(r"&POINT\n +ATOMS (.*)\n.*\n +WEIGHTS (.*)", colvar)
        if points:
            atoms = tuple(tuple((int(a) - 1, float(w)) for a, w in zip(p.split(), q.split())) for p, q in points)
        else:
            atoms = tuple(int(a) - 1 for a in re.search(r"ATOMS (.*)", colvar).group(1).split())
        if "AXIS Z" in colvar:
            kind = "distance_z"
        for shift in [0] if "INTERMOLECULAR" in section else first:
            result.append((kind, atoms if points else tuple(a + shift for a in atoms)))
    return result


def fractional(r, h):
    cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    volume = dot(h[0], cross(h[1], h[2]))
    return [dot(r, cross(h[(k + 1) % 3], h[(k + 2) % 3])) / volume for k in range(3)]


def nearest(a, b, h):
    """Vector from b to the nearest image of a."""
    d = [x - y for x, y in zip(a, b)]
    s = [round(x) for x in fractional(d, h)]
    return [d[c] - sum(s[k] * h[k][c] for k in range(3)) for c in range(3)]


def value(kind, atoms, r, h):
    """Value of a constrained quantity in one MD step."""
    points = [r[a] if isinstance(a, int) else [sum(w * r[i][c] for i, w in a) for c in range(3)] for a in atoms]
    norm = lambda v: math.sqrt(sum(x * x for x in v))
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    d = [nearest(points[i + 1], points[i], h) for i in range(len(points) - 1)]
    if kind == "distance":
        return norm(d[0])
    if kind == "distance_z":
        return abs(d[0][2])
    if kind == "distance_function":
        return norm(d[0]) - norm(d[2])
    if kind == "angle":
        return math.acos(-dot(d[0], d[1]) / norm(d[0]) / norm(d[1]))
    if kind == "torsion":
        n1, n2 = cross(d[0], d[1]), cross(d[1], d[2])
        return math.atan2(dot(cross(n1, n2), d[1]) / norm(d[1]), dot(n1, n2))
    raise ValueError(kind)


def energy_change(run):
    return max(abs(e - run["energy"][1]) for e in run["energy"][1:])


def largest_error(case, run):
    error = 0.0
    for kind, atoms in constraints(case):
        start = value(kind, atoms, run["pos"][0], run["cell"][0])
        for r, h in zip(run["pos"], run["cell"]):
            difference = value(kind, atoms, r, h) - start
            if kind == "torsion":
                difference -= 2.0 * math.pi * round(difference / (2.0 * math.pi))
            error = max(error, abs(difference))
    return error


def difference(a, b, positions):
    """Largest differences of two runs: position (angstrom), conserved quantity (hartree), pressure (bar), volume (angstrom^3)."""
    dr = 0.0
    if positions:
        for r, s, h in zip(a["pos"], b["pos"], a["cell"]):
            dr = max([dr] + [abs(x) for p, q in zip(r, s) for x in nearest(p, q, h)])
    return [dr] + [max(abs(x - y) for x, y in zip(a[k], b[k])) for k in ("energy", "pressure", "volume")]


def agree(d):
    return d[0] <= MAX_POSITION and d[1] <= MAX_ENERGY and d[2] <= MAX_PRESSURE and d[3] <= MAX_VOLUME


def reference(name, names):
    """The same system in the form that avoids the errors, None if there is none.

    G4X6 and six COLLECTIVE distances are compared with each other: neither of them avoids all errors in NPT."""
    plain = name.removesuffix("_across")
    if plain + "_one_list" in names:
        return plain + "_one_list"
    if plain != name:
        return plain
    return {"g3x3_as_3_collective": "g3x3", "g4x6": "g4x6_as_6_collective", "g4x6_as_6_collective": "g4x6"}.get(name)


def control(name):
    """The same system without the constraint between molecules."""
    kind = name.split("_")[0]
    return kind + ("_ions" if "_ions" in name else "")


def group(name):
    if name.endswith("_one_list"):
        return "all distances in one list"
    if name == control(name) or "_collective" in name:
        return "no constraint between molecules"
    if "ions" in name:
        return "distance between two ions in water"
    if name.replace("_across", "").endswith("_distance"):
        return "distance between two molecules"
    if name.endswith("g3x3"):
        return "G3X3 between three molecules"
    return "other collective variable between molecules"


LABELS = {"current_master": "current CP2K master", "with_restore": "positions of other ranks", "with_joint": "+ joint convergence",
          "with_fix": "+ periodic images, cell motion (all fixes)"}


def check(case, n, run, runs, names, limit):
    """Numbers for the table and the list of violated criteria of one run."""
    if isinstance(run, str):
        return None, [run]
    name, ensemble = case.split("__")
    numbers = {"error": largest_error(case, run), "change": energy_change(run), "reference": None}
    wrong = []
    if numbers["error"] > MAX_ERROR:
        wrong.append("constraint not fulfilled")
    if numbers["change"] > CONTROL_FACTOR * energy_change(limit):
        wrong.append("conserved quantity changes")
    if n == 2 and isinstance(runs[case, 1], dict) and not agree(difference(run, runs[case, 1], True)):
        wrong.append("differs from 1 rank")
    other = reference(name, names)
    if other and isinstance(runs["%s__%s" % (other, ensemble), 1], dict):
        numbers["reference"] = difference(run, runs["%s__%s" % (other, ensemble), 1], ensemble in ("NVE", "NVT"))
        if not agree(numbers["reference"]):
            wrong.append("differs from " + other)
    return numbers, wrong


def main():
    labels = sys.argv[1:] or list(LABELS)
    cases = cases_in_input()
    names = list(dict.fromkeys(c.split("__")[0] for c in cases))
    limits = {(k, e): read_run("%s__%s" % (k, e), "with_fix", 1) for k in {control(n) for n in names} for e in ("NVE", "NVT", "NPT_I", "NPT_F")}
    result = {}
    for label in labels:
        runs = {(c, n): read_run(c, label, n) for c in cases for n in (1, 2)}
        for (case, n), run in runs.items():
            name, ensemble = case.split("__")
            result[label, case, n] = check(case, n, run, runs, names, limits[control(name), ensemble])
    summary = ["| cases | runs | " + " | ".join(LABELS[l] for l in labels) + " |", "|---|---|" + "---|" * len(labels)]
    for g in list(dict.fromkeys(group(n) for n in names)) + ["all"]:
        members = [c for c in cases if g in ("all", group(c.split("__")[0]))]
        counts = ["%d" % sum(bool(result[label, c, n][1]) for c in members for n in (1, 2)) for label in labels]
        summary.append("| %s | %d | %s |" % (g, 2 * len(members), " | ".join(counts)))
    lines = ["# Table of all test cases", "", "Number of wrong runs with the current CP2K master and with the fixes, which build on each other:", ""]
    lines += summary + ["", "Largest error of a constrained distance (Å), angle or torsion (rad), largest change of the conserved quantity after the first "
                        "step, and largest difference to the same system in the other form (conserved quantity, pressure), all from the run on 1 MPI rank; "
                        "the last column holds for 1 and 2 ranks. The criteria are in `make_table.py`.", ""]
    for label in labels:
        lines += ["## " + LABELS[label], "",
                  "| system | ensemble | constraint error | conserved quantity (Ha) | difference: conserved quantity (Ha) | difference: pressure (bar) | 1 rank | 2 ranks |",
                  "|---|---|---|---|---|---|---|---|"]
        for case in cases:
            numbers = result[label, case, 1][0]
            cells = ["-"] * 4
            if numbers:
                cells[:2] = ["%.1e" % numbers["error"], "%.1e" % numbers["change"]]
                if numbers["reference"]:
                    cells[2:] = ["%.1e" % numbers["reference"][1], "%.1e" % numbers["reference"][2]]
            verdicts = ["; ".join(result[label, case, n][1]) or "right" for n in (1, 2)]
            lines.append("| %s | %s | %s | %s |" % (*case.split("__"), " | ".join(cells), " | ".join(verdicts)))
        lines.append("")
    open(os.path.join(HERE, "table_of_all_test_cases.md"), "w").write("\n".join(lines))
    print("\n".join(summary))


if __name__ == "__main__":
    main()
