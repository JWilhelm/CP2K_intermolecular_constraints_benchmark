# CP2K: constraints between molecules (`INTERMOLECULAR COLLECTIVE`) together with constraints inside molecules

## What is wrong

A fixed distance (or angle, torsion, ...) between two molecules is common in MD, for example to compute a free-energy profile. Together with `HBONDS`, `G3X3` or `G4X6` inside the molecules, or when the distance crosses the cell boundary, the current CP2K master gives wrong pressures, wrong cells and distances that are not kept. The causes:

1. **Positions of atoms on other MPI ranks** stay overwritten after a collective variable was evaluated, and the pressure of the `INTERMOLECULAR` constraints is counted once per rank (pull request "Fix INTERMOLECULAR constraints G3X3 and G4X6"). The result depends on the number of MPI ranks.
2. **No joint solution** (first pull request here): after the constraints between molecules, those inside the molecules are not checked again; and a repeated pass forgets the constraint forces already applied, so that they are missing in the pressure of all molecules.
3. **Periodic images and cell motion** (second pull request here): the pressure uses the positions as they are, not the nearest images; in NPT, SHAKE evaluates the variable with the old cell, RATTLE multiplies the gradient by the matrix of the constraint force, and `G4X6` corrects the velocities with the matrix of the positions.

## Test set

`make_inputs.py` writes all inputs; `inputs/cases.txt` lists the 180 of them: 45 systems of 32 H2O molecules (two of them replaced by K+ and F- in the systems with `ions`) or 64 NH3 molecules, in NVE, NVT, NPT_I and NPT_F, 50 MD steps of 0.5 fs, each on 1 and 2 MPI ranks (360 runs). The set was fixed before the runs with the corrected code. The inputs of the ions got `ISOLATED_ATOMS` after the first runs, because CP2K took K-F for a bond and stopped; all runs of these systems were repeated. No run was removed.

Names: `<constraints inside the molecules>_<constraint between molecules>`, then

- no ending: the molecules of the constraint are nearest images of each other;
- `_across`: the same system, some of these molecules translated by a cell vector. Nothing may change;
- `_one_list`: the same system with every distance as its own `COLLECTIVE` constraint with `INTERMOLECULAR`. All constraints are then solved in one list, which avoids cause 2. On 1 rank these runs are right with the current CP2K master, too.

## What counts as right

The criteria are at the top of `make_table.py`: all 50 steps; every constrained quantity within 1e-6 (angstrom, rad) of its value in every step; the conserved quantity changes at most five times as much as without the constraint between molecules; 2 ranks agree with 1 rank; the result agrees with the other form of the same system (positions 1e-5 angstrom, conserved quantity 1e-6 hartree, pressure 1 bar, volume 1e-3 angstrom^3).

## Result (number of wrong runs; the fixes build on each other)

| cases | runs | current CP2K master | cause 1 fixed | causes 1 and 2 fixed | all fixed |
|---|---|---|---|---|---|
| no constraint between molecules | 64 | 12 | 12 | 12 | 0 |
| distance between two molecules | 64 | 60 | 56 | 40 | 0 |
| all distances in one list | 88 | 44 | 0 | 0 | 0 |
| distance between two ions in water | 32 | 32 | 32 | 20 | 0 |
| other collective variable between molecules | 96 | 96 | 96 | 48 | 0 |
| G3X3 between three molecules | 16 | 16 | 16 | 0 | 0 |
| all | 360 | 260 | 212 | 120 | 0 |

All runs are in `table_of_all_test_cases.md`. The 12 wrong runs that are left with causes 1 and 2 fixed for systems not across the boundary (`G3X3` and `G4X6` with a constraint between molecules, NPT) and the 12 without a constraint between molecules (`g3x3_as_3_collective`, `g4x6`, `g4x6_as_6_collective`, NPT) differ by less than 5 bar and 4e-6 hartree: these are the errors of RATTLE and `G4X6` of cause 3.

## Not covered

- `G3X3` or `G4X6` and a collective variable inside the same molecule; `FIX_POINT`; RESPA; the NPE ensembles.
- Collective variables other than distance, angle, torsion and distance function: the pressure still uses the positions as they are.

## Additional runs

`DISTANCE_FUNCTION` with `PBC F` for molecules on different sides of the cell boundary (`pbc_false/`: `hbonds_distance_difference_across` and the one-list form, 1 rank). These runs were added because the first version of the fix used periodic images there, too, which gave wrong pressures. With the final version both forms agree (conserved quantity 1e-9 hartree, pressure 0.02 bar).

## Files

- `make_inputs.py`, `start_structures/`: write `inputs/`.
- `run_all.sh <cp2k.psmp> <label> <cores> [ranks] [cases]`: runs the inputs, output in `outputs_<label>_np<ranks>/` (`.exit`: exit code and seconds, 124 = stopped after 60 s).
- `outputs_<label>.tar.xz`: the outputs on 1 and 2 ranks; unpack them before `make_table.py` (`for f in outputs_*.tar.xz; do tar xJf $f; done`).
- `make_table.py`: writes `table_of_all_test_cases.md` and prints the summary.
- `neutral_paths.py`: account name and paths of the computer in the outputs were replaced by neutral words with this script.

## Versions

- `current_master`: the current CP2K master of 22 Dec 2026 (45d27ec); the changed files are the same in e6d9c78a69, on which the fixes are built.
- `with_restore`: e6d9c78a69 with the three pull requests for constraints with fixed atoms, the third one with the correction of cause 1.
- `with_joint`: the same with the first pull request; `with_fix`: with both.
- GCC 14.3, Open MPI, release build, one OpenMP thread.
