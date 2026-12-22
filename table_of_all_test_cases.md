# Table of all test cases

Number of wrong runs with the current CP2K master and with the fixes, which build on each other:

| cases | runs | current CP2K master | positions of other ranks | + joint convergence | + periodic images, cell motion (all fixes) |
|---|---|---|---|---|---|
| no constraint between molecules | 64 | 12 | 12 | 12 | 0 |
| distance between two molecules | 64 | 60 | 56 | 40 | 0 |
| all distances in one list | 88 | 44 | 0 | 0 | 0 |
| distance between two ions in water | 32 | 32 | 32 | 20 | 0 |
| other collective variable between molecules | 96 | 96 | 96 | 48 | 0 |
| G3X3 between three molecules | 16 | 16 | 16 | 0 | 0 |
| all | 360 | 260 | 212 | 120 | 0 |

Largest error of a constrained distance (Å), angle or torsion (rad), largest change of the conserved quantity after the first step, and largest difference to the same system in the other form (conserved quantity, pressure), all from the run on 1 MPI rank; the last column holds for 1 and 2 ranks. The criteria are in `make_table.py`.

## current CP2K master

| system | ensemble | constraint error | conserved quantity (Ha) | difference: conserved quantity (Ha) | difference: pressure (bar) | 1 rank | 2 ranks |
|---|---|---|---|---|---|---|---|
| flexible | NVE | 0.0e+00 | 5.4e-04 | - | - | right | right |
| flexible | NVT | 0.0e+00 | 2.2e-04 | - | - | right | right |
| flexible | NPT_I | 0.0e+00 | 3.3e-04 | - | - | right | right |
| flexible | NPT_F | 0.0e+00 | 2.4e-04 | - | - | right | right |
| hbonds | NVE | 2.2e-10 | 7.0e-05 | - | - | right | right |
| hbonds | NVT | 1.8e-10 | 5.0e-05 | - | - | right | right |
| hbonds | NPT_I | 1.8e-10 | 7.0e-05 | - | - | right | right |
| hbonds | NPT_F | 1.8e-10 | 7.1e-05 | - | - | right | right |
| g3x3 | NVE | 2.1e-10 | 1.5e-05 | - | - | right | right |
| g3x3 | NVT | 1.9e-10 | 1.2e-05 | - | - | right | right |
| g3x3 | NPT_I | 2.2e-10 | 1.1e-05 | - | - | right | right |
| g3x3 | NPT_F | 1.9e-10 | 8.0e-06 | - | - | right | right |
| g4x6 | NVE | 2.1e-10 | 2.0e-05 | 0.0e+00 | 7.0e-03 | right | right |
| g4x6 | NVT | 1.9e-10 | 1.8e-05 | 1.0e-09 | 5.0e-03 | right | right |
| g4x6 | NPT_I | 2.1e-10 | 1.4e-05 | 2.8e-08 | 4.3e-01 | differs from g4x6_as_6_collective | differs from g4x6_as_6_collective |
| g4x6 | NPT_F | 1.9e-10 | 1.9e-05 | 4.3e-07 | 3.8e-01 | differs from g4x6_as_6_collective | differs from g4x6_as_6_collective |
| g3x3_as_3_collective | NVE | 2.3e-10 | 1.5e-05 | 1.0e-09 | 8.7e-03 | right | right |
| g3x3_as_3_collective | NVT | 2.2e-10 | 1.2e-05 | 1.0e-09 | 3.4e-03 | right | right |
| g3x3_as_3_collective | NPT_I | 2.2e-10 | 1.1e-05 | 2.3e-07 | 1.0e+00 | differs from g3x3 | differs from g3x3 |
| g3x3_as_3_collective | NPT_F | 2.0e-10 | 9.6e-06 | 1.6e-06 | 2.8e+00 | differs from g3x3 | differs from g3x3 |
| g4x6_as_6_collective | NVE | 2.6e-10 | 2.0e-05 | 0.0e+00 | 7.0e-03 | right | right |
| g4x6_as_6_collective | NVT | 2.4e-10 | 1.8e-05 | 1.0e-09 | 5.0e-03 | right | right |
| g4x6_as_6_collective | NPT_I | 2.2e-10 | 1.4e-05 | 2.8e-08 | 4.3e-01 | differs from g4x6 | differs from g4x6 |
| g4x6_as_6_collective | NPT_F | 2.1e-10 | 1.9e-05 | 4.3e-07 | 3.8e-01 | differs from g4x6 | differs from g4x6 |
| hbonds_ions | NVE | 1.8e-10 | 5.4e-05 | - | - | right | right |
| hbonds_ions | NVT | 2.0e-10 | 1.0e-04 | - | - | right | right |
| hbonds_ions | NPT_I | 2.0e-10 | 6.0e-05 | - | - | right | right |
| hbonds_ions | NPT_F | 1.9e-10 | 6.4e-05 | - | - | right | right |
| g3x3_ions | NVE | 2.3e-10 | 3.4e-05 | - | - | right | right |
| g3x3_ions | NVT | 2.2e-10 | 3.0e-05 | - | - | right | right |
| g3x3_ions | NPT_I | 2.1e-10 | 2.9e-05 | - | - | right | right |
| g3x3_ions | NPT_F | 2.6e-10 | 3.0e-05 | - | - | right | right |
| flexible_distance | NVE | 1.2e-10 | 5.3e-04 | - | - | right | differs from 1 rank |
| flexible_distance | NVT | 1.5e-10 | 2.2e-04 | - | - | right | differs from 1 rank |
| flexible_distance | NPT_I | 1.4e-10 | 3.3e-04 | - | - | right | differs from 1 rank |
| flexible_distance | NPT_F | 1.4e-10 | 2.3e-04 | - | - | right | differs from 1 rank |
| flexible_distance_across | NVE | 1.2e-10 | 5.3e-04 | 0.0e+00 | 1.2e+03 | differs from flexible_distance | differs from 1 rank; differs from flexible_distance |
| flexible_distance_across | NVT | 1.5e-10 | 2.2e-04 | 0.0e+00 | 9.5e+02 | differs from flexible_distance | differs from 1 rank; differs from flexible_distance |
| flexible_distance_across | NPT_I | 8.9e-04 | 3.3e-04 | 1.0e-04 | 2.0e+03 | constraint not fulfilled; differs from flexible_distance | constraint not fulfilled; differs from 1 rank; differs from flexible_distance |
| flexible_distance_across | NPT_F | 3.8e-03 | 4.7e-04 | 4.2e-04 | 9.0e+03 | constraint not fulfilled; differs from flexible_distance | constraint not fulfilled; differs from 1 rank; differs from flexible_distance |
| hbonds_distance | NVE | 5.6e-04 | 6.4e-05 | 5.6e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_distance_one_list |
| hbonds_distance | NVT | 2.0e-04 | 5.4e-05 | 3.3e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_distance_one_list |
| hbonds_distance | NPT_I | 1.1e-09 | 4.3e-02 | 4.3e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_distance_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_distance_one_list |
| hbonds_distance | NPT_F | 7.0e-10 | 6.5e-02 | 6.6e-02 | 3.1e+04 | conserved quantity changes; differs from hbonds_distance_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_distance_one_list |
| hbonds_distance_across | NVE | 5.6e-04 | 6.4e-05 | 5.6e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_distance_one_list |
| hbonds_distance_across | NVT | 2.0e-04 | 5.4e-05 | 3.3e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_distance_one_list |
| hbonds_distance_across | NPT_I | 2.5e-03 | 4.5e-02 | 4.5e-02 | 3.2e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_distance_one_list |
| hbonds_distance_across | NPT_F | 2.1e-03 | 6.5e-02 | 6.6e-02 | 3.5e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_distance_one_list |
| hbonds_distance_one_list | NVE | 1.9e-10 | 7.0e-05 | - | - | right | differs from 1 rank |
| hbonds_distance_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | differs from 1 rank |
| hbonds_distance_one_list | NPT_I | 1.9e-10 | 7.0e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_distance_one_list | NPT_F | 2.0e-10 | 7.2e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| g3x3_distance | NVE | 5.7e-04 | 1.0e-05 | 5.3e-06 | 3.2e+04 | constraint not fulfilled; differs from g3x3_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from g3x3_distance_one_list |
| g3x3_distance | NVT | 2.3e-04 | 1.7e-05 | 5.1e-06 | 3.1e+04 | constraint not fulfilled; differs from g3x3_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from g3x3_distance_one_list |
| g3x3_distance | NPT_I | 2.2e-09 | 4.7e-02 | 4.7e-02 | 3.0e+04 | conserved quantity changes; differs from g3x3_distance_one_list | conserved quantity changes; differs from 1 rank; differs from g3x3_distance_one_list |
| g3x3_distance | NPT_F | 1.8e-09 | 7.0e-02 | 7.0e-02 | 3.0e+04 | conserved quantity changes; differs from g3x3_distance_one_list | conserved quantity changes; differs from 1 rank; differs from g3x3_distance_one_list |
| g3x3_distance_across | NVE | 5.7e-04 | 1.0e-05 | 5.3e-06 | 3.1e+04 | constraint not fulfilled; differs from g3x3_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from g3x3_distance_one_list |
| g3x3_distance_across | NVT | 2.3e-04 | 1.7e-05 | 5.1e-06 | 3.2e+04 | constraint not fulfilled; differs from g3x3_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from g3x3_distance_one_list |
| g3x3_distance_across | NPT_I | 2.7e-03 | 4.8e-02 | 4.8e-02 | 3.1e+04 | constraint not fulfilled; conserved quantity changes; differs from g3x3_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from g3x3_distance_one_list |
| g3x3_distance_across | NPT_F | 2.3e-03 | 7.0e-02 | 7.1e-02 | 3.4e+04 | constraint not fulfilled; conserved quantity changes; differs from g3x3_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from g3x3_distance_one_list |
| g3x3_distance_one_list | NVE | 2.0e-10 | 1.6e-05 | - | - | right | differs from 1 rank |
| g3x3_distance_one_list | NVT | 2.0e-10 | 1.2e-05 | - | - | right | differs from 1 rank |
| g3x3_distance_one_list | NPT_I | 2.0e-10 | 1.1e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| g3x3_distance_one_list | NPT_F | 1.9e-10 | 9.7e-06 | - | - | right | conserved quantity changes; differs from 1 rank |
| g4x6_distance | NVE | 1.2e-03 | 3.0e-05 | 2.3e-05 | 1.5e+04 | constraint not fulfilled; differs from g4x6_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from g4x6_distance_one_list |
| g4x6_distance | NVT | 1.7e-04 | 1.1e-05 | 6.7e-06 | 1.3e+04 | constraint not fulfilled; differs from g4x6_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from g4x6_distance_one_list |
| g4x6_distance | NPT_I | 1.2e-08 | 3.1e-02 | 3.1e-02 | 1.1e+04 | conserved quantity changes; differs from g4x6_distance_one_list | conserved quantity changes; differs from 1 rank; differs from g4x6_distance_one_list |
| g4x6_distance | NPT_F | 4.4e-09 | 4.6e-02 | 4.7e-02 | 1.1e+04 | conserved quantity changes; differs from g4x6_distance_one_list | conserved quantity changes; differs from 1 rank; differs from g4x6_distance_one_list |
| g4x6_distance_across | NVE | 1.2e-03 | 3.0e-05 | 2.3e-05 | 1.7e+04 | constraint not fulfilled; differs from g4x6_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from g4x6_distance_one_list |
| g4x6_distance_across | NVT | 1.7e-04 | 1.1e-05 | 6.7e-06 | 1.3e+04 | constraint not fulfilled; differs from g4x6_distance_one_list | constraint not fulfilled; differs from 1 rank; differs from g4x6_distance_one_list |
| g4x6_distance_across | NPT_I | 6.7e-03 | 2.7e-02 | 2.7e-02 | 7.3e+04 | constraint not fulfilled; conserved quantity changes; differs from g4x6_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from g4x6_distance_one_list |
| g4x6_distance_across | NPT_F | - | - | - | - | hangs | hangs |
| g4x6_distance_one_list | NVE | 2.1e-10 | 2.0e-05 | - | - | right | differs from 1 rank |
| g4x6_distance_one_list | NVT | 2.1e-10 | 1.8e-05 | - | - | right | differs from 1 rank |
| g4x6_distance_one_list | NPT_I | 2.1e-10 | 1.4e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| g4x6_distance_one_list | NPT_F | 2.0e-10 | 1.9e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_ions_distance | NVE | 1.8e-10 | 5.4e-05 | 1.0e-09 | 3.1e+04 | differs from hbonds_ions_distance_one_list | differs from 1 rank; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance | NVT | 1.9e-10 | 1.0e-04 | 0.0e+00 | 3.1e+04 | differs from hbonds_ions_distance_one_list | differs from 1 rank; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance | NPT_I | 1.9e-10 | 6.7e-03 | 6.6e-03 | 2.9e+04 | conserved quantity changes; differs from hbonds_ions_distance_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance | NPT_F | 1.9e-10 | 1.7e-02 | 1.7e-02 | 2.9e+04 | conserved quantity changes; differs from hbonds_ions_distance_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_across | NVE | 1.8e-10 | 5.4e-05 | 1.0e-09 | 3.0e+04 | differs from hbonds_ions_distance_one_list | differs from 1 rank; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_across | NVT | 1.9e-10 | 1.0e-04 | 0.0e+00 | 3.0e+04 | differs from hbonds_ions_distance_one_list | differs from 1 rank; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_across | NPT_I | - | - | - | - | hangs | hangs |
| hbonds_ions_distance_across | NPT_F | 2.0e-03 | 5.8e-02 | 5.8e-02 | 3.1e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_ions_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_one_list | NVE | 1.8e-10 | 5.4e-05 | - | - | right | differs from 1 rank |
| hbonds_ions_distance_one_list | NVT | 1.8e-10 | 1.0e-04 | - | - | right | differs from 1 rank |
| hbonds_ions_distance_one_list | NPT_I | 1.7e-10 | 6.0e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_ions_distance_one_list | NPT_F | 1.8e-10 | 6.4e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| g3x3_ions_distance | NVE | 2.1e-10 | 3.4e-05 | 1.0e-09 | 3.0e+04 | differs from g3x3_ions_distance_one_list | differs from 1 rank; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance | NVT | 2.0e-10 | 2.9e-05 | 1.0e-09 | 2.9e+04 | differs from g3x3_ions_distance_one_list | differs from 1 rank; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance | NPT_I | 2.0e-10 | 8.3e-03 | 8.1e-03 | 2.7e+04 | conserved quantity changes; differs from g3x3_ions_distance_one_list | conserved quantity changes; differs from 1 rank; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance | NPT_F | 2.1e-10 | 5.6e-02 | 5.7e-02 | 2.7e+04 | conserved quantity changes; differs from g3x3_ions_distance_one_list | conserved quantity changes; differs from 1 rank; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_across | NVE | 2.1e-10 | 3.4e-05 | 1.0e-09 | 2.8e+04 | differs from g3x3_ions_distance_one_list | differs from 1 rank; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_across | NVT | 2.0e-10 | 2.9e-05 | 1.0e-09 | 2.8e+04 | differs from g3x3_ions_distance_one_list | differs from 1 rank; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_across | NPT_I | - | - | - | - | hangs | hangs |
| g3x3_ions_distance_across | NPT_F | 2.1e-03 | 6.2e-02 | 6.2e-02 | 3.0e+04 | constraint not fulfilled; conserved quantity changes; differs from g3x3_ions_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_one_list | NVE | 1.9e-10 | 3.4e-05 | - | - | right | differs from 1 rank |
| g3x3_ions_distance_one_list | NVT | 1.7e-10 | 2.9e-05 | - | - | right | differs from 1 rank |
| g3x3_ions_distance_one_list | NPT_I | 1.9e-10 | 2.9e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| g3x3_ions_distance_one_list | NPT_F | 1.9e-10 | 2.9e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_distance_z | NVE | 1.8e-03 | 1.3e-04 | 5.7e-05 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_z_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_distance_z_one_list |
| hbonds_distance_z | NVT | 5.5e-04 | 5.0e-05 | 1.2e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_z_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_distance_z_one_list |
| hbonds_distance_z | NPT_I | 6.2e-09 | 4.4e-02 | 4.4e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_distance_z_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_distance_z_one_list |
| hbonds_distance_z | NPT_F | 2.9e-10 | 6.5e-02 | 6.5e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_distance_z_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NVE | 1.8e-03 | 1.3e-04 | 5.7e-05 | 3.7e+04 | constraint not fulfilled; differs from hbonds_distance_z_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NVT | 5.5e-04 | 5.0e-05 | 1.2e-06 | 3.5e+04 | constraint not fulfilled; differs from hbonds_distance_z_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NPT_I | 8.0e-03 | 4.3e-02 | 4.2e-02 | 2.1e+05 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_z_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NPT_F | - | - | - | - | hangs | hangs |
| hbonds_distance_z_one_list | NVE | 1.7e-10 | 7.0e-05 | - | - | right | differs from 1 rank |
| hbonds_distance_z_one_list | NVT | 1.8e-10 | 5.0e-05 | - | - | right | differs from 1 rank |
| hbonds_distance_z_one_list | NPT_I | 1.8e-10 | 7.0e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_distance_z_one_list | NPT_F | 1.8e-10 | 7.2e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_centres_of_mass | NVE | 2.0e-10 | 7.0e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_centres_of_mass_one_list | differs from 1 rank; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_centres_of_mass_one_list | differs from 1 rank; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass | NPT_I | 1.9e-10 | 7.3e-03 | 7.3e-03 | 6.6e+03 | conserved quantity changes; differs from hbonds_centres_of_mass_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass | NPT_F | 1.8e-10 | 5.0e-02 | 5.0e-02 | 3.1e+04 | conserved quantity changes; differs from hbonds_centres_of_mass_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NVE | 2.0e-10 | 7.0e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_centres_of_mass_one_list | differs from 1 rank; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_centres_of_mass_one_list | differs from 1 rank; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NPT_I | 1.2e-03 | 8.1e-03 | 7.9e-03 | 9.6e+03 | constraint not fulfilled; conserved quantity changes; differs from hbonds_centres_of_mass_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NPT_F | 2.2e-03 | 6.5e-02 | 6.6e-02 | 3.5e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_centres_of_mass_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_one_list | NVE | 2.0e-10 | 7.0e-05 | - | - | right | differs from 1 rank |
| hbonds_centres_of_mass_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | differs from 1 rank |
| hbonds_centres_of_mass_one_list | NPT_I | 1.8e-10 | 7.0e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_centres_of_mass_one_list | NPT_F | 1.8e-10 | 7.1e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_two_distances | NVE | 1.7e-09 | 7.1e-05 | 1.0e-09 | 3.3e+04 | differs from hbonds_two_distances_one_list | differs from 1 rank; differs from hbonds_two_distances_one_list |
| hbonds_two_distances | NVT | 1.5e-09 | 5.2e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_two_distances_one_list | differs from 1 rank; differs from hbonds_two_distances_one_list |
| hbonds_two_distances | NPT_I | 2.1e-10 | 4.2e-02 | 4.2e-02 | 3.1e+04 | conserved quantity changes; differs from hbonds_two_distances_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_two_distances_one_list |
| hbonds_two_distances | NPT_F | 2.6e-10 | 6.3e-02 | 6.4e-02 | 3.1e+04 | conserved quantity changes; differs from hbonds_two_distances_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NVE | 1.7e-09 | 7.1e-05 | 1.0e-09 | 3.3e+04 | differs from hbonds_two_distances_one_list | differs from 1 rank; differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NVT | 1.5e-09 | 5.2e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_two_distances_one_list | differs from 1 rank; differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NPT_I | 2.6e-03 | 4.4e-02 | 4.4e-02 | 3.2e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_two_distances_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NPT_F | 4.8e-03 | 6.1e-02 | 6.2e-02 | 3.1e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_two_distances_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_two_distances_one_list |
| hbonds_two_distances_one_list | NVE | 1.9e-10 | 7.1e-05 | - | - | right | differs from 1 rank |
| hbonds_two_distances_one_list | NVT | 2.0e-10 | 5.2e-05 | - | - | right | differs from 1 rank |
| hbonds_two_distances_one_list | NPT_I | 2.1e-10 | 7.2e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_two_distances_one_list | NPT_F | 1.9e-10 | 7.2e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_distance_difference | NVE | 1.8e-10 | 7.1e-05 | 1.0e-09 | 3.3e+04 | differs from hbonds_distance_difference_one_list | differs from 1 rank; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference | NVT | 2.6e-10 | 5.1e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_distance_difference_one_list | differs from 1 rank; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference | NPT_I | 2.0e-10 | 4.4e-02 | 4.4e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_distance_difference_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference | NPT_F | 1.9e-10 | 6.6e-02 | 6.6e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_distance_difference_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NVE | 1.8e-10 | 7.1e-05 | 1.0e-09 | 3.3e+04 | differs from hbonds_distance_difference_one_list | differs from 1 rank; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NVT | 2.6e-10 | 5.1e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_distance_difference_one_list | differs from 1 rank; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NPT_I | 2.7e-03 | 4.4e-02 | 4.3e-02 | 3.3e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_difference_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NPT_F | 4.1e-03 | 6.2e-02 | 6.3e-02 | 3.0e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_difference_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_one_list | NVE | 1.9e-10 | 7.1e-05 | - | - | right | differs from 1 rank |
| hbonds_distance_difference_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | differs from 1 rank |
| hbonds_distance_difference_one_list | NPT_I | 2.0e-10 | 7.1e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_distance_difference_one_list | NPT_F | 2.2e-10 | 7.2e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_angle | NVE | 3.2e-06 | 7.0e-05 | 1.1e-07 | 3.3e+04 | constraint not fulfilled; differs from hbonds_angle_one_list | constraint not fulfilled; differs from hbonds_angle_one_list |
| hbonds_angle | NVT | 3.6e-06 | 6.5e-05 | 1.5e-05 | 3.3e+04 | constraint not fulfilled; differs from hbonds_angle_one_list | constraint not fulfilled; differs from hbonds_angle_one_list |
| hbonds_angle | NPT_I | 1.6e-08 | 4.4e-02 | 4.4e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_angle_one_list | conserved quantity changes; differs from hbonds_angle_one_list |
| hbonds_angle | NPT_F | 2.0e-10 | 6.5e-02 | 6.6e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_angle_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_angle_one_list |
| hbonds_angle_across | NVE | 3.2e-06 | 7.0e-05 | 1.1e-07 | 3.3e+04 | constraint not fulfilled; differs from hbonds_angle_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_angle_one_list |
| hbonds_angle_across | NVT | 3.6e-06 | 6.5e-05 | 1.5e-05 | 3.5e+04 | constraint not fulfilled; differs from hbonds_angle_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_angle_one_list |
| hbonds_angle_across | NPT_I | 5.2e-03 | 4.4e-02 | 4.4e-02 | 3.3e+05 | constraint not fulfilled; conserved quantity changes; differs from hbonds_angle_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_angle_one_list |
| hbonds_angle_across | NPT_F | 7.7e-03 | 5.4e-02 | 5.4e-02 | 4.0e+05 | constraint not fulfilled; conserved quantity changes; differs from hbonds_angle_one_list | hangs |
| hbonds_angle_one_list | NVE | 1.7e-10 | 7.0e-05 | - | - | right | differs from 1 rank |
| hbonds_angle_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | differs from 1 rank |
| hbonds_angle_one_list | NPT_I | 1.9e-10 | 7.1e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_angle_one_list | NPT_F | 1.9e-10 | 7.1e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_torsion | NVE | 8.4e-05 | 1.4e-04 | 6.9e-05 | 3.3e+04 | constraint not fulfilled; differs from hbonds_torsion_one_list | constraint not fulfilled; differs from hbonds_torsion_one_list |
| hbonds_torsion | NVT | 8.3e-05 | 4.7e-05 | 4.0e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_torsion_one_list | constraint not fulfilled; differs from hbonds_torsion_one_list |
| hbonds_torsion | NPT_I | 1.4e-08 | 4.4e-02 | 4.4e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_torsion_one_list | conserved quantity changes; differs from hbonds_torsion_one_list |
| hbonds_torsion | NPT_F | 9.6e-09 | 6.5e-02 | 6.6e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_torsion_one_list | conserved quantity changes; differs from 1 rank; differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NVE | 8.4e-05 | 1.4e-04 | 6.9e-05 | 3.3e+04 | constraint not fulfilled; differs from hbonds_torsion_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NVT | 8.3e-05 | 4.7e-05 | 4.0e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_torsion_one_list | constraint not fulfilled; differs from 1 rank; differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NPT_I | 2.5e-04 | 4.4e-02 | 4.4e-02 | 3.2e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_torsion_one_list | constraint not fulfilled; conserved quantity changes; differs from 1 rank; differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NPT_F | 9.4e-04 | 6.5e-02 | 6.6e-02 | 3.2e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_torsion_one_list | hangs |
| hbonds_torsion_one_list | NVE | 1.0e-08 | 6.8e-05 | - | - | right | differs from 1 rank |
| hbonds_torsion_one_list | NVT | 1.0e-08 | 5.1e-05 | - | - | right | differs from 1 rank |
| hbonds_torsion_one_list | NPT_I | 9.6e-09 | 7.0e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_torsion_one_list | NPT_F | 7.9e-09 | 7.1e-05 | - | - | right | conserved quantity changes; differs from 1 rank |
| hbonds_g3x3 | NVE | - | - | - | - | stops: atoms DO NOT match | stops: atoms DO NOT match |
| hbonds_g3x3 | NVT | - | - | - | - | stops: atoms DO NOT match | stops: atoms DO NOT match |
| hbonds_g3x3 | NPT_I | - | - | - | - | stops: atoms DO NOT match | stops: atoms DO NOT match |
| hbonds_g3x3 | NPT_F | - | - | - | - | stops: atoms DO NOT match | stops: atoms DO NOT match |
| g3x3_g3x3 | NVE | - | - | - | - | stops: atoms DO NOT match | stops: atoms DO NOT match |
| g3x3_g3x3 | NVT | - | - | - | - | stops: atoms DO NOT match | stops: atoms DO NOT match |
| g3x3_g3x3 | NPT_I | - | - | - | - | stops: atoms DO NOT match | stops: atoms DO NOT match |
| g3x3_g3x3 | NPT_F | - | - | - | - | stops: atoms DO NOT match | stops: atoms DO NOT match |

## positions of other ranks

| system | ensemble | constraint error | conserved quantity (Ha) | difference: conserved quantity (Ha) | difference: pressure (bar) | 1 rank | 2 ranks |
|---|---|---|---|---|---|---|---|
| flexible | NVE | 0.0e+00 | 5.4e-04 | - | - | right | right |
| flexible | NVT | 0.0e+00 | 2.2e-04 | - | - | right | right |
| flexible | NPT_I | 0.0e+00 | 3.3e-04 | - | - | right | right |
| flexible | NPT_F | 0.0e+00 | 2.4e-04 | - | - | right | right |
| hbonds | NVE | 2.2e-10 | 7.0e-05 | - | - | right | right |
| hbonds | NVT | 1.8e-10 | 5.0e-05 | - | - | right | right |
| hbonds | NPT_I | 1.8e-10 | 7.0e-05 | - | - | right | right |
| hbonds | NPT_F | 1.8e-10 | 7.1e-05 | - | - | right | right |
| g3x3 | NVE | 2.1e-10 | 1.5e-05 | - | - | right | right |
| g3x3 | NVT | 1.9e-10 | 1.2e-05 | - | - | right | right |
| g3x3 | NPT_I | 2.2e-10 | 1.1e-05 | - | - | right | right |
| g3x3 | NPT_F | 1.9e-10 | 8.0e-06 | - | - | right | right |
| g4x6 | NVE | 2.1e-10 | 2.0e-05 | 0.0e+00 | 7.0e-03 | right | right |
| g4x6 | NVT | 1.9e-10 | 1.8e-05 | 1.0e-09 | 5.0e-03 | right | right |
| g4x6 | NPT_I | 2.1e-10 | 1.4e-05 | 2.8e-08 | 4.3e-01 | differs from g4x6_as_6_collective | differs from g4x6_as_6_collective |
| g4x6 | NPT_F | 1.9e-10 | 1.9e-05 | 4.3e-07 | 3.8e-01 | differs from g4x6_as_6_collective | differs from g4x6_as_6_collective |
| g3x3_as_3_collective | NVE | 2.3e-10 | 1.5e-05 | 1.0e-09 | 8.7e-03 | right | right |
| g3x3_as_3_collective | NVT | 2.2e-10 | 1.2e-05 | 1.0e-09 | 3.4e-03 | right | right |
| g3x3_as_3_collective | NPT_I | 2.2e-10 | 1.1e-05 | 2.3e-07 | 1.0e+00 | differs from g3x3 | differs from g3x3 |
| g3x3_as_3_collective | NPT_F | 2.0e-10 | 9.6e-06 | 1.6e-06 | 2.8e+00 | differs from g3x3 | differs from g3x3 |
| g4x6_as_6_collective | NVE | 2.6e-10 | 2.0e-05 | 0.0e+00 | 7.0e-03 | right | right |
| g4x6_as_6_collective | NVT | 2.4e-10 | 1.8e-05 | 1.0e-09 | 5.0e-03 | right | right |
| g4x6_as_6_collective | NPT_I | 2.2e-10 | 1.4e-05 | 2.8e-08 | 4.3e-01 | differs from g4x6 | differs from g4x6 |
| g4x6_as_6_collective | NPT_F | 2.1e-10 | 1.9e-05 | 4.3e-07 | 3.8e-01 | differs from g4x6 | differs from g4x6 |
| hbonds_ions | NVE | 1.8e-10 | 5.4e-05 | - | - | right | right |
| hbonds_ions | NVT | 2.0e-10 | 1.0e-04 | - | - | right | right |
| hbonds_ions | NPT_I | 2.0e-10 | 6.0e-05 | - | - | right | right |
| hbonds_ions | NPT_F | 1.9e-10 | 6.4e-05 | - | - | right | right |
| g3x3_ions | NVE | 2.3e-10 | 3.4e-05 | - | - | right | right |
| g3x3_ions | NVT | 2.2e-10 | 3.0e-05 | - | - | right | right |
| g3x3_ions | NPT_I | 2.1e-10 | 2.9e-05 | - | - | right | right |
| g3x3_ions | NPT_F | 2.6e-10 | 3.0e-05 | - | - | right | right |
| flexible_distance | NVE | 1.2e-10 | 5.3e-04 | - | - | right | right |
| flexible_distance | NVT | 1.5e-10 | 2.2e-04 | - | - | right | right |
| flexible_distance | NPT_I | 1.4e-10 | 3.3e-04 | - | - | right | right |
| flexible_distance | NPT_F | 1.4e-10 | 2.3e-04 | - | - | right | right |
| flexible_distance_across | NVE | 1.2e-10 | 5.3e-04 | 0.0e+00 | 1.2e+03 | differs from flexible_distance | differs from flexible_distance |
| flexible_distance_across | NVT | 1.5e-10 | 2.2e-04 | 0.0e+00 | 9.5e+02 | differs from flexible_distance | differs from flexible_distance |
| flexible_distance_across | NPT_I | 8.9e-04 | 3.3e-04 | 1.0e-04 | 2.0e+03 | constraint not fulfilled; differs from flexible_distance | constraint not fulfilled; differs from flexible_distance |
| flexible_distance_across | NPT_F | 3.8e-03 | 4.7e-04 | 4.2e-04 | 9.0e+03 | constraint not fulfilled; differs from flexible_distance | constraint not fulfilled; differs from flexible_distance |
| hbonds_distance | NVE | 5.6e-04 | 6.4e-05 | 5.6e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_one_list | constraint not fulfilled; differs from hbonds_distance_one_list |
| hbonds_distance | NVT | 2.0e-04 | 5.4e-05 | 3.3e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_one_list | constraint not fulfilled; differs from hbonds_distance_one_list |
| hbonds_distance | NPT_I | 1.1e-09 | 4.3e-02 | 4.3e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_distance_one_list | conserved quantity changes; differs from hbonds_distance_one_list |
| hbonds_distance | NPT_F | 7.0e-10 | 6.5e-02 | 6.6e-02 | 3.1e+04 | conserved quantity changes; differs from hbonds_distance_one_list | conserved quantity changes; differs from hbonds_distance_one_list |
| hbonds_distance_across | NVE | 5.6e-04 | 6.4e-05 | 5.6e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_one_list | constraint not fulfilled; differs from hbonds_distance_one_list |
| hbonds_distance_across | NVT | 2.0e-04 | 5.4e-05 | 3.3e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_one_list | constraint not fulfilled; differs from hbonds_distance_one_list |
| hbonds_distance_across | NPT_I | 2.5e-03 | 4.5e-02 | 4.5e-02 | 3.2e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_one_list |
| hbonds_distance_across | NPT_F | 2.1e-03 | 6.5e-02 | 6.6e-02 | 3.5e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_one_list |
| hbonds_distance_one_list | NVE | 1.9e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_distance_one_list | NPT_I | 1.9e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_one_list | NPT_F | 2.0e-10 | 7.2e-05 | - | - | right | right |
| g3x3_distance | NVE | 5.7e-04 | 1.0e-05 | 5.3e-06 | 3.2e+04 | constraint not fulfilled; differs from g3x3_distance_one_list | constraint not fulfilled; differs from g3x3_distance_one_list |
| g3x3_distance | NVT | 2.3e-04 | 1.7e-05 | 5.1e-06 | 3.1e+04 | constraint not fulfilled; differs from g3x3_distance_one_list | constraint not fulfilled; differs from g3x3_distance_one_list |
| g3x3_distance | NPT_I | 2.2e-09 | 4.7e-02 | 4.7e-02 | 3.0e+04 | conserved quantity changes; differs from g3x3_distance_one_list | conserved quantity changes; differs from g3x3_distance_one_list |
| g3x3_distance | NPT_F | 1.8e-09 | 7.0e-02 | 7.0e-02 | 3.0e+04 | conserved quantity changes; differs from g3x3_distance_one_list | conserved quantity changes; differs from g3x3_distance_one_list |
| g3x3_distance_across | NVE | 5.7e-04 | 1.0e-05 | 5.3e-06 | 3.1e+04 | constraint not fulfilled; differs from g3x3_distance_one_list | constraint not fulfilled; differs from g3x3_distance_one_list |
| g3x3_distance_across | NVT | 2.3e-04 | 1.7e-05 | 5.1e-06 | 3.2e+04 | constraint not fulfilled; differs from g3x3_distance_one_list | constraint not fulfilled; differs from g3x3_distance_one_list |
| g3x3_distance_across | NPT_I | 2.7e-03 | 4.8e-02 | 4.8e-02 | 3.1e+04 | constraint not fulfilled; conserved quantity changes; differs from g3x3_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from g3x3_distance_one_list |
| g3x3_distance_across | NPT_F | 2.3e-03 | 7.0e-02 | 7.1e-02 | 3.4e+04 | constraint not fulfilled; conserved quantity changes; differs from g3x3_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from g3x3_distance_one_list |
| g3x3_distance_one_list | NVE | 2.0e-10 | 1.6e-05 | - | - | right | right |
| g3x3_distance_one_list | NVT | 2.0e-10 | 1.2e-05 | - | - | right | right |
| g3x3_distance_one_list | NPT_I | 2.0e-10 | 1.1e-05 | - | - | right | right |
| g3x3_distance_one_list | NPT_F | 1.9e-10 | 9.7e-06 | - | - | right | right |
| g4x6_distance | NVE | 1.2e-03 | 3.0e-05 | 2.3e-05 | 1.5e+04 | constraint not fulfilled; differs from g4x6_distance_one_list | constraint not fulfilled; differs from g4x6_distance_one_list |
| g4x6_distance | NVT | 1.7e-04 | 1.1e-05 | 6.7e-06 | 1.3e+04 | constraint not fulfilled; differs from g4x6_distance_one_list | constraint not fulfilled; differs from g4x6_distance_one_list |
| g4x6_distance | NPT_I | 1.2e-08 | 3.1e-02 | 3.1e-02 | 1.1e+04 | conserved quantity changes; differs from g4x6_distance_one_list | conserved quantity changes; differs from g4x6_distance_one_list |
| g4x6_distance | NPT_F | 4.4e-09 | 4.6e-02 | 4.7e-02 | 1.1e+04 | conserved quantity changes; differs from g4x6_distance_one_list | conserved quantity changes; differs from g4x6_distance_one_list |
| g4x6_distance_across | NVE | 1.2e-03 | 3.0e-05 | 2.3e-05 | 1.7e+04 | constraint not fulfilled; differs from g4x6_distance_one_list | constraint not fulfilled; differs from g4x6_distance_one_list |
| g4x6_distance_across | NVT | 1.7e-04 | 1.1e-05 | 6.7e-06 | 1.3e+04 | constraint not fulfilled; differs from g4x6_distance_one_list | constraint not fulfilled; differs from g4x6_distance_one_list |
| g4x6_distance_across | NPT_I | 6.7e-03 | 2.7e-02 | 2.7e-02 | 7.3e+04 | constraint not fulfilled; conserved quantity changes; differs from g4x6_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from g4x6_distance_one_list |
| g4x6_distance_across | NPT_F | - | - | - | - | hangs | hangs |
| g4x6_distance_one_list | NVE | 2.1e-10 | 2.0e-05 | - | - | right | right |
| g4x6_distance_one_list | NVT | 2.1e-10 | 1.8e-05 | - | - | right | right |
| g4x6_distance_one_list | NPT_I | 2.1e-10 | 1.4e-05 | - | - | right | right |
| g4x6_distance_one_list | NPT_F | 2.0e-10 | 1.9e-05 | - | - | right | right |
| hbonds_ions_distance | NVE | 1.8e-10 | 5.4e-05 | 1.0e-09 | 3.1e+04 | differs from hbonds_ions_distance_one_list | differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance | NVT | 1.9e-10 | 1.0e-04 | 0.0e+00 | 3.1e+04 | differs from hbonds_ions_distance_one_list | differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance | NPT_I | 1.9e-10 | 6.7e-03 | 6.6e-03 | 2.9e+04 | conserved quantity changes; differs from hbonds_ions_distance_one_list | conserved quantity changes; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance | NPT_F | 1.9e-10 | 1.7e-02 | 1.7e-02 | 2.9e+04 | conserved quantity changes; differs from hbonds_ions_distance_one_list | conserved quantity changes; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_across | NVE | 1.8e-10 | 5.4e-05 | 1.0e-09 | 3.0e+04 | differs from hbonds_ions_distance_one_list | differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_across | NVT | 1.9e-10 | 1.0e-04 | 0.0e+00 | 3.0e+04 | differs from hbonds_ions_distance_one_list | differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_across | NPT_I | - | - | - | - | hangs | hangs |
| hbonds_ions_distance_across | NPT_F | 2.0e-03 | 5.8e-02 | 5.8e-02 | 3.1e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_ions_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_one_list | NVE | 1.8e-10 | 5.4e-05 | - | - | right | right |
| hbonds_ions_distance_one_list | NVT | 1.8e-10 | 1.0e-04 | - | - | right | right |
| hbonds_ions_distance_one_list | NPT_I | 1.7e-10 | 6.0e-05 | - | - | right | right |
| hbonds_ions_distance_one_list | NPT_F | 1.8e-10 | 6.4e-05 | - | - | right | right |
| g3x3_ions_distance | NVE | 2.1e-10 | 3.4e-05 | 1.0e-09 | 3.0e+04 | differs from g3x3_ions_distance_one_list | differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance | NVT | 2.0e-10 | 2.9e-05 | 1.0e-09 | 2.9e+04 | differs from g3x3_ions_distance_one_list | differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance | NPT_I | 2.0e-10 | 8.3e-03 | 8.1e-03 | 2.7e+04 | conserved quantity changes; differs from g3x3_ions_distance_one_list | conserved quantity changes; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance | NPT_F | 2.1e-10 | 5.6e-02 | 5.7e-02 | 2.7e+04 | conserved quantity changes; differs from g3x3_ions_distance_one_list | conserved quantity changes; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_across | NVE | 2.1e-10 | 3.4e-05 | 1.0e-09 | 2.8e+04 | differs from g3x3_ions_distance_one_list | differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_across | NVT | 2.0e-10 | 2.9e-05 | 1.0e-09 | 2.8e+04 | differs from g3x3_ions_distance_one_list | differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_across | NPT_I | - | - | - | - | hangs | hangs |
| g3x3_ions_distance_across | NPT_F | 2.1e-03 | 6.2e-02 | 6.2e-02 | 3.0e+04 | constraint not fulfilled; conserved quantity changes; differs from g3x3_ions_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_one_list | NVE | 1.9e-10 | 3.4e-05 | - | - | right | right |
| g3x3_ions_distance_one_list | NVT | 1.7e-10 | 2.9e-05 | - | - | right | right |
| g3x3_ions_distance_one_list | NPT_I | 1.9e-10 | 2.9e-05 | - | - | right | right |
| g3x3_ions_distance_one_list | NPT_F | 1.9e-10 | 2.9e-05 | - | - | right | right |
| hbonds_distance_z | NVE | 1.8e-03 | 1.3e-04 | 5.7e-05 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_z_one_list | constraint not fulfilled; differs from hbonds_distance_z_one_list |
| hbonds_distance_z | NVT | 5.5e-04 | 5.0e-05 | 1.2e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_distance_z_one_list | constraint not fulfilled; differs from hbonds_distance_z_one_list |
| hbonds_distance_z | NPT_I | 6.2e-09 | 4.4e-02 | 4.4e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_distance_z_one_list | conserved quantity changes; differs from hbonds_distance_z_one_list |
| hbonds_distance_z | NPT_F | 2.9e-10 | 6.5e-02 | 6.5e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_distance_z_one_list | conserved quantity changes; differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NVE | 1.8e-03 | 1.3e-04 | 5.7e-05 | 3.7e+04 | constraint not fulfilled; differs from hbonds_distance_z_one_list | constraint not fulfilled; differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NVT | 5.5e-04 | 5.0e-05 | 1.2e-06 | 3.5e+04 | constraint not fulfilled; differs from hbonds_distance_z_one_list | constraint not fulfilled; differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NPT_I | 8.0e-03 | 4.3e-02 | 4.2e-02 | 2.1e+05 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_z_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NPT_F | - | - | - | - | hangs | hangs |
| hbonds_distance_z_one_list | NVE | 1.7e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_z_one_list | NVT | 1.8e-10 | 5.0e-05 | - | - | right | right |
| hbonds_distance_z_one_list | NPT_I | 1.8e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_z_one_list | NPT_F | 1.8e-10 | 7.2e-05 | - | - | right | right |
| hbonds_centres_of_mass | NVE | 2.0e-10 | 7.0e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_centres_of_mass_one_list | differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_centres_of_mass_one_list | differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass | NPT_I | 1.9e-10 | 7.3e-03 | 7.3e-03 | 6.6e+03 | conserved quantity changes; differs from hbonds_centres_of_mass_one_list | conserved quantity changes; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass | NPT_F | 1.8e-10 | 5.0e-02 | 5.0e-02 | 3.1e+04 | conserved quantity changes; differs from hbonds_centres_of_mass_one_list | conserved quantity changes; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NVE | 2.0e-10 | 7.0e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_centres_of_mass_one_list | differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_centres_of_mass_one_list | differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NPT_I | 1.2e-03 | 8.1e-03 | 7.9e-03 | 9.6e+03 | constraint not fulfilled; conserved quantity changes; differs from hbonds_centres_of_mass_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NPT_F | 2.2e-03 | 6.5e-02 | 6.6e-02 | 3.5e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_centres_of_mass_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_one_list | NVE | 2.0e-10 | 7.0e-05 | - | - | right | right |
| hbonds_centres_of_mass_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_centres_of_mass_one_list | NPT_I | 1.8e-10 | 7.0e-05 | - | - | right | right |
| hbonds_centres_of_mass_one_list | NPT_F | 1.8e-10 | 7.1e-05 | - | - | right | right |
| hbonds_two_distances | NVE | 1.7e-09 | 7.1e-05 | 1.0e-09 | 3.3e+04 | differs from hbonds_two_distances_one_list | differs from hbonds_two_distances_one_list |
| hbonds_two_distances | NVT | 1.5e-09 | 5.2e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_two_distances_one_list | differs from hbonds_two_distances_one_list |
| hbonds_two_distances | NPT_I | 2.1e-10 | 4.2e-02 | 4.2e-02 | 3.1e+04 | conserved quantity changes; differs from hbonds_two_distances_one_list | conserved quantity changes; differs from hbonds_two_distances_one_list |
| hbonds_two_distances | NPT_F | 2.6e-10 | 6.3e-02 | 6.4e-02 | 3.1e+04 | conserved quantity changes; differs from hbonds_two_distances_one_list | conserved quantity changes; differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NVE | 1.7e-09 | 7.1e-05 | 1.0e-09 | 3.3e+04 | differs from hbonds_two_distances_one_list | differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NVT | 1.5e-09 | 5.2e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_two_distances_one_list | differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NPT_I | 2.6e-03 | 4.4e-02 | 4.4e-02 | 3.2e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_two_distances_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NPT_F | 4.8e-03 | 6.1e-02 | 6.2e-02 | 3.1e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_two_distances_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_two_distances_one_list |
| hbonds_two_distances_one_list | NVE | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_two_distances_one_list | NVT | 2.0e-10 | 5.2e-05 | - | - | right | right |
| hbonds_two_distances_one_list | NPT_I | 2.1e-10 | 7.2e-05 | - | - | right | right |
| hbonds_two_distances_one_list | NPT_F | 1.9e-10 | 7.2e-05 | - | - | right | right |
| hbonds_distance_difference | NVE | 1.8e-10 | 7.1e-05 | 1.0e-09 | 3.3e+04 | differs from hbonds_distance_difference_one_list | differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference | NVT | 2.6e-10 | 5.1e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_distance_difference_one_list | differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference | NPT_I | 2.0e-10 | 4.4e-02 | 4.4e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_distance_difference_one_list | conserved quantity changes; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference | NPT_F | 1.9e-10 | 6.6e-02 | 6.6e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_distance_difference_one_list | conserved quantity changes; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NVE | 1.8e-10 | 7.1e-05 | 1.0e-09 | 3.3e+04 | differs from hbonds_distance_difference_one_list | differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NVT | 2.6e-10 | 5.1e-05 | 0.0e+00 | 3.3e+04 | differs from hbonds_distance_difference_one_list | differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NPT_I | 2.7e-03 | 4.4e-02 | 4.3e-02 | 3.3e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_difference_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NPT_F | 4.1e-03 | 6.2e-02 | 6.3e-02 | 3.0e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_difference_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_one_list | NVE | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_distance_difference_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_distance_difference_one_list | NPT_I | 2.0e-10 | 7.1e-05 | - | - | right | right |
| hbonds_distance_difference_one_list | NPT_F | 2.2e-10 | 7.2e-05 | - | - | right | right |
| hbonds_angle | NVE | 3.2e-06 | 7.0e-05 | 1.1e-07 | 3.3e+04 | constraint not fulfilled; differs from hbonds_angle_one_list | constraint not fulfilled; differs from hbonds_angle_one_list |
| hbonds_angle | NVT | 3.6e-06 | 6.5e-05 | 1.5e-05 | 3.3e+04 | constraint not fulfilled; differs from hbonds_angle_one_list | constraint not fulfilled; differs from hbonds_angle_one_list |
| hbonds_angle | NPT_I | 1.6e-08 | 4.4e-02 | 4.4e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_angle_one_list | conserved quantity changes; differs from hbonds_angle_one_list |
| hbonds_angle | NPT_F | 2.0e-10 | 6.5e-02 | 6.6e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_angle_one_list | conserved quantity changes; differs from hbonds_angle_one_list |
| hbonds_angle_across | NVE | 3.2e-06 | 7.0e-05 | 1.1e-07 | 3.3e+04 | constraint not fulfilled; differs from hbonds_angle_one_list | constraint not fulfilled; differs from hbonds_angle_one_list |
| hbonds_angle_across | NVT | 3.6e-06 | 6.5e-05 | 1.5e-05 | 3.5e+04 | constraint not fulfilled; differs from hbonds_angle_one_list | constraint not fulfilled; differs from hbonds_angle_one_list |
| hbonds_angle_across | NPT_I | 5.2e-03 | 4.4e-02 | 4.4e-02 | 3.3e+05 | constraint not fulfilled; conserved quantity changes; differs from hbonds_angle_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_angle_one_list |
| hbonds_angle_across | NPT_F | 7.7e-03 | 5.4e-02 | 5.4e-02 | 4.0e+05 | constraint not fulfilled; conserved quantity changes; differs from hbonds_angle_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_angle_one_list |
| hbonds_angle_one_list | NVE | 1.7e-10 | 7.0e-05 | - | - | right | right |
| hbonds_angle_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_angle_one_list | NPT_I | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_angle_one_list | NPT_F | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_torsion | NVE | 8.4e-05 | 1.4e-04 | 6.9e-05 | 3.3e+04 | constraint not fulfilled; differs from hbonds_torsion_one_list | constraint not fulfilled; differs from hbonds_torsion_one_list |
| hbonds_torsion | NVT | 8.3e-05 | 4.7e-05 | 4.0e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_torsion_one_list | constraint not fulfilled; differs from hbonds_torsion_one_list |
| hbonds_torsion | NPT_I | 1.4e-08 | 4.4e-02 | 4.4e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_torsion_one_list | conserved quantity changes; differs from hbonds_torsion_one_list |
| hbonds_torsion | NPT_F | 9.6e-09 | 6.5e-02 | 6.6e-02 | 3.2e+04 | conserved quantity changes; differs from hbonds_torsion_one_list | conserved quantity changes; differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NVE | 8.4e-05 | 1.4e-04 | 6.9e-05 | 3.3e+04 | constraint not fulfilled; differs from hbonds_torsion_one_list | constraint not fulfilled; differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NVT | 8.3e-05 | 4.7e-05 | 4.0e-06 | 3.3e+04 | constraint not fulfilled; differs from hbonds_torsion_one_list | constraint not fulfilled; differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NPT_I | 2.5e-04 | 4.4e-02 | 4.4e-02 | 3.2e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_torsion_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NPT_F | 9.4e-04 | 6.5e-02 | 6.6e-02 | 3.2e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_torsion_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_torsion_one_list |
| hbonds_torsion_one_list | NVE | 1.0e-08 | 6.8e-05 | - | - | right | right |
| hbonds_torsion_one_list | NVT | 1.0e-08 | 5.1e-05 | - | - | right | right |
| hbonds_torsion_one_list | NPT_I | 9.6e-09 | 7.0e-05 | - | - | right | right |
| hbonds_torsion_one_list | NPT_F | 7.9e-09 | 7.1e-05 | - | - | right | right |
| hbonds_g3x3 | NVE | 4.5e-05 | 7.0e-05 | - | - | constraint not fulfilled | constraint not fulfilled |
| hbonds_g3x3 | NVT | 6.9e-05 | 5.3e-05 | - | - | constraint not fulfilled | constraint not fulfilled |
| hbonds_g3x3 | NPT_I | - | - | - | - | stops: constraints cannot be fulfilled | stops: constraints cannot be fulfilled |
| hbonds_g3x3 | NPT_F | - | - | - | - | stops: constraints cannot be fulfilled | stops: constraints cannot be fulfilled |
| g3x3_g3x3 | NVE | 6.9e-05 | 1.3e-05 | - | - | constraint not fulfilled | constraint not fulfilled |
| g3x3_g3x3 | NVT | 9.3e-05 | 1.1e-05 | - | - | constraint not fulfilled | constraint not fulfilled |
| g3x3_g3x3 | NPT_I | - | - | - | - | stops: constraints cannot be fulfilled | stops: constraints cannot be fulfilled |
| g3x3_g3x3 | NPT_F | - | - | - | - | stops: constraints cannot be fulfilled | stops: constraints cannot be fulfilled |

## + joint convergence

| system | ensemble | constraint error | conserved quantity (Ha) | difference: conserved quantity (Ha) | difference: pressure (bar) | 1 rank | 2 ranks |
|---|---|---|---|---|---|---|---|
| flexible | NVE | 0.0e+00 | 5.4e-04 | - | - | right | right |
| flexible | NVT | 0.0e+00 | 2.2e-04 | - | - | right | right |
| flexible | NPT_I | 0.0e+00 | 3.3e-04 | - | - | right | right |
| flexible | NPT_F | 0.0e+00 | 2.4e-04 | - | - | right | right |
| hbonds | NVE | 2.2e-10 | 7.0e-05 | - | - | right | right |
| hbonds | NVT | 1.8e-10 | 5.0e-05 | - | - | right | right |
| hbonds | NPT_I | 1.8e-10 | 7.0e-05 | - | - | right | right |
| hbonds | NPT_F | 1.8e-10 | 7.1e-05 | - | - | right | right |
| g3x3 | NVE | 2.1e-10 | 1.5e-05 | - | - | right | right |
| g3x3 | NVT | 1.9e-10 | 1.2e-05 | - | - | right | right |
| g3x3 | NPT_I | 2.2e-10 | 1.1e-05 | - | - | right | right |
| g3x3 | NPT_F | 1.9e-10 | 8.0e-06 | - | - | right | right |
| g4x6 | NVE | 2.1e-10 | 2.0e-05 | 0.0e+00 | 7.0e-03 | right | right |
| g4x6 | NVT | 1.9e-10 | 1.8e-05 | 1.0e-09 | 5.0e-03 | right | right |
| g4x6 | NPT_I | 2.1e-10 | 1.4e-05 | 2.8e-08 | 4.3e-01 | differs from g4x6_as_6_collective | differs from g4x6_as_6_collective |
| g4x6 | NPT_F | 1.9e-10 | 1.9e-05 | 4.3e-07 | 3.8e-01 | differs from g4x6_as_6_collective | differs from g4x6_as_6_collective |
| g3x3_as_3_collective | NVE | 2.3e-10 | 1.5e-05 | 1.0e-09 | 8.7e-03 | right | right |
| g3x3_as_3_collective | NVT | 2.2e-10 | 1.2e-05 | 1.0e-09 | 3.4e-03 | right | right |
| g3x3_as_3_collective | NPT_I | 2.2e-10 | 1.1e-05 | 2.3e-07 | 1.0e+00 | differs from g3x3 | differs from g3x3 |
| g3x3_as_3_collective | NPT_F | 2.0e-10 | 9.6e-06 | 1.6e-06 | 2.8e+00 | differs from g3x3 | differs from g3x3 |
| g4x6_as_6_collective | NVE | 2.6e-10 | 2.0e-05 | 0.0e+00 | 7.0e-03 | right | right |
| g4x6_as_6_collective | NVT | 2.4e-10 | 1.8e-05 | 1.0e-09 | 5.0e-03 | right | right |
| g4x6_as_6_collective | NPT_I | 2.2e-10 | 1.4e-05 | 2.8e-08 | 4.3e-01 | differs from g4x6 | differs from g4x6 |
| g4x6_as_6_collective | NPT_F | 2.1e-10 | 1.9e-05 | 4.3e-07 | 3.8e-01 | differs from g4x6 | differs from g4x6 |
| hbonds_ions | NVE | 1.8e-10 | 5.4e-05 | - | - | right | right |
| hbonds_ions | NVT | 2.0e-10 | 1.0e-04 | - | - | right | right |
| hbonds_ions | NPT_I | 2.0e-10 | 6.0e-05 | - | - | right | right |
| hbonds_ions | NPT_F | 1.9e-10 | 6.4e-05 | - | - | right | right |
| g3x3_ions | NVE | 2.3e-10 | 3.4e-05 | - | - | right | right |
| g3x3_ions | NVT | 2.2e-10 | 3.0e-05 | - | - | right | right |
| g3x3_ions | NPT_I | 2.1e-10 | 2.9e-05 | - | - | right | right |
| g3x3_ions | NPT_F | 2.6e-10 | 3.0e-05 | - | - | right | right |
| flexible_distance | NVE | 1.2e-10 | 5.3e-04 | - | - | right | right |
| flexible_distance | NVT | 1.5e-10 | 2.2e-04 | - | - | right | right |
| flexible_distance | NPT_I | 1.4e-10 | 3.3e-04 | - | - | right | right |
| flexible_distance | NPT_F | 1.4e-10 | 2.3e-04 | - | - | right | right |
| flexible_distance_across | NVE | 1.2e-10 | 5.3e-04 | 0.0e+00 | 1.2e+03 | differs from flexible_distance | differs from flexible_distance |
| flexible_distance_across | NVT | 1.5e-10 | 2.2e-04 | 0.0e+00 | 9.5e+02 | differs from flexible_distance | differs from flexible_distance |
| flexible_distance_across | NPT_I | 8.9e-04 | 3.3e-04 | 1.0e-04 | 2.0e+03 | constraint not fulfilled; differs from flexible_distance | constraint not fulfilled; differs from flexible_distance |
| flexible_distance_across | NPT_F | 3.8e-03 | 4.7e-04 | 4.2e-04 | 9.0e+03 | constraint not fulfilled; differs from flexible_distance | constraint not fulfilled; differs from flexible_distance |
| hbonds_distance | NVE | 1.9e-10 | 7.0e-05 | 0.0e+00 | 1.4e-03 | right | right |
| hbonds_distance | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 1.1e-03 | right | right |
| hbonds_distance | NPT_I | 1.9e-10 | 7.0e-05 | 0.0e+00 | 1.8e-02 | right | right |
| hbonds_distance | NPT_F | 1.9e-10 | 7.2e-05 | 0.0e+00 | 1.5e-02 | right | right |
| hbonds_distance_across | NVE | 1.9e-10 | 7.0e-05 | 0.0e+00 | 5.7e+02 | differs from hbonds_distance_one_list | differs from hbonds_distance_one_list |
| hbonds_distance_across | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 5.0e+02 | differs from hbonds_distance_one_list | differs from hbonds_distance_one_list |
| hbonds_distance_across | NPT_I | 5.8e-04 | 1.1e-04 | 1.3e-04 | 1.5e+03 | constraint not fulfilled; differs from hbonds_distance_one_list | constraint not fulfilled; differs from hbonds_distance_one_list |
| hbonds_distance_across | NPT_F | 3.7e-03 | 2.2e-04 | 4.0e-04 | 6.6e+03 | constraint not fulfilled; differs from hbonds_distance_one_list | constraint not fulfilled; differs from hbonds_distance_one_list |
| hbonds_distance_one_list | NVE | 1.9e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_distance_one_list | NPT_I | 1.9e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_one_list | NPT_F | 2.0e-10 | 7.2e-05 | - | - | right | right |
| g3x3_distance | NVE | 2.0e-10 | 1.6e-05 | 0.0e+00 | 5.0e-03 | right | right |
| g3x3_distance | NVT | 2.0e-10 | 1.2e-05 | 1.0e-09 | 2.0e-03 | right | right |
| g3x3_distance | NPT_I | 2.2e-10 | 1.1e-05 | 2.5e-07 | 1.1e+00 | differs from g3x3_distance_one_list | differs from g3x3_distance_one_list |
| g3x3_distance | NPT_F | 2.2e-10 | 8.1e-06 | 1.6e-06 | 3.0e+00 | differs from g3x3_distance_one_list | differs from g3x3_distance_one_list |
| g3x3_distance_across | NVE | 2.0e-10 | 1.6e-05 | 0.0e+00 | 5.1e+02 | differs from g3x3_distance_one_list | differs from g3x3_distance_one_list |
| g3x3_distance_across | NVT | 2.0e-10 | 1.2e-05 | 1.0e-09 | 6.3e+02 | differs from g3x3_distance_one_list | differs from g3x3_distance_one_list |
| g3x3_distance_across | NPT_I | 4.7e-04 | 3.7e-05 | 1.0e-04 | 1.1e+03 | constraint not fulfilled; differs from g3x3_distance_one_list | constraint not fulfilled; differs from g3x3_distance_one_list |
| g3x3_distance_across | NPT_F | 3.8e-03 | 3.2e-04 | 3.5e-04 | 6.8e+03 | constraint not fulfilled; conserved quantity changes; differs from g3x3_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from g3x3_distance_one_list |
| g3x3_distance_one_list | NVE | 2.0e-10 | 1.6e-05 | - | - | right | right |
| g3x3_distance_one_list | NVT | 2.0e-10 | 1.2e-05 | - | - | right | right |
| g3x3_distance_one_list | NPT_I | 2.0e-10 | 1.1e-05 | - | - | right | right |
| g3x3_distance_one_list | NPT_F | 1.9e-10 | 9.7e-06 | - | - | right | right |
| g4x6_distance | NVE | 2.0e-10 | 2.0e-05 | 1.0e-09 | 5.5e-03 | right | right |
| g4x6_distance | NVT | 2.1e-10 | 1.8e-05 | 1.0e-09 | 6.0e-03 | right | right |
| g4x6_distance | NPT_I | 2.1e-10 | 1.4e-05 | 3.0e-08 | 4.1e-01 | differs from g4x6_distance_one_list | differs from g4x6_distance_one_list |
| g4x6_distance | NPT_F | 2.2e-10 | 1.9e-05 | 4.0e-07 | 4.1e-01 | differs from g4x6_distance_one_list | differs from g4x6_distance_one_list |
| g4x6_distance_across | NVE | 2.0e-10 | 2.0e-05 | 1.0e-09 | 5.2e+02 | differs from g4x6_distance_one_list | differs from g4x6_distance_one_list |
| g4x6_distance_across | NVT | 2.1e-10 | 1.8e-05 | 1.0e-09 | 4.8e+02 | differs from g4x6_distance_one_list | differs from g4x6_distance_one_list |
| g4x6_distance_across | NPT_I | 1.4e-03 | 4.2e-04 | 5.4e-04 | 1.7e+04 | constraint not fulfilled; conserved quantity changes; differs from g4x6_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from g4x6_distance_one_list |
| g4x6_distance_across | NPT_F | 1.2e-03 | 1.1e-04 | 6.1e-05 | 1.2e+04 | constraint not fulfilled; conserved quantity changes; differs from g4x6_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from g4x6_distance_one_list |
| g4x6_distance_one_list | NVE | 2.1e-10 | 2.0e-05 | - | - | right | right |
| g4x6_distance_one_list | NVT | 2.1e-10 | 1.8e-05 | - | - | right | right |
| g4x6_distance_one_list | NPT_I | 2.1e-10 | 1.4e-05 | - | - | right | right |
| g4x6_distance_one_list | NPT_F | 2.0e-10 | 1.9e-05 | - | - | right | right |
| hbonds_ions_distance | NVE | 1.8e-10 | 5.4e-05 | 0.0e+00 | 3.5e-04 | right | right |
| hbonds_ions_distance | NVT | 1.8e-10 | 1.0e-04 | 0.0e+00 | 3.6e-04 | right | right |
| hbonds_ions_distance | NPT_I | 1.8e-10 | 6.0e-05 | 1.0e-09 | 2.7e-03 | right | right |
| hbonds_ions_distance | NPT_F | 2.1e-10 | 6.4e-05 | 0.0e+00 | 6.2e-04 | right | right |
| hbonds_ions_distance_across | NVE | 1.8e-10 | 5.4e-05 | 0.0e+00 | 2.4e+03 | differs from hbonds_ions_distance_one_list | differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_across | NVT | 1.8e-10 | 1.0e-04 | 0.0e+00 | 2.3e+03 | differs from hbonds_ions_distance_one_list | differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_across | NPT_I | 6.4e-04 | 9.0e-04 | 9.2e-04 | 2.4e+03 | constraint not fulfilled; conserved quantity changes; differs from hbonds_ions_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_across | NPT_F | 5.3e-03 | 4.0e-03 | 3.8e-03 | 2.1e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_ions_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_ions_distance_one_list |
| hbonds_ions_distance_one_list | NVE | 1.8e-10 | 5.4e-05 | - | - | right | right |
| hbonds_ions_distance_one_list | NVT | 1.8e-10 | 1.0e-04 | - | - | right | right |
| hbonds_ions_distance_one_list | NPT_I | 1.7e-10 | 6.0e-05 | - | - | right | right |
| hbonds_ions_distance_one_list | NPT_F | 1.8e-10 | 6.4e-05 | - | - | right | right |
| g3x3_ions_distance | NVE | 2.1e-10 | 3.4e-05 | 1.0e-09 | 2.1e-03 | right | right |
| g3x3_ions_distance | NVT | 2.0e-10 | 2.9e-05 | 1.0e-09 | 1.3e-03 | right | right |
| g3x3_ions_distance | NPT_I | 2.2e-10 | 2.9e-05 | 2.6e-07 | 1.1e+00 | differs from g3x3_ions_distance_one_list | differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance | NPT_F | 1.9e-10 | 2.9e-05 | 3.1e-06 | 4.5e+00 | differs from g3x3_ions_distance_one_list | differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_across | NVE | 2.1e-10 | 3.4e-05 | 1.0e-09 | 2.4e+03 | differs from g3x3_ions_distance_one_list | differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_across | NVT | 2.0e-10 | 2.9e-05 | 1.0e-09 | 2.3e+03 | differs from g3x3_ions_distance_one_list | differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_across | NPT_I | 6.1e-04 | 9.9e-04 | 1.0e-03 | 2.3e+03 | constraint not fulfilled; conserved quantity changes; differs from g3x3_ions_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_across | NPT_F | 5.8e-03 | 5.0e-03 | 4.8e-03 | 2.2e+04 | constraint not fulfilled; conserved quantity changes; differs from g3x3_ions_distance_one_list | constraint not fulfilled; conserved quantity changes; differs from g3x3_ions_distance_one_list |
| g3x3_ions_distance_one_list | NVE | 1.9e-10 | 3.4e-05 | - | - | right | right |
| g3x3_ions_distance_one_list | NVT | 1.7e-10 | 2.9e-05 | - | - | right | right |
| g3x3_ions_distance_one_list | NPT_I | 1.9e-10 | 2.9e-05 | - | - | right | right |
| g3x3_ions_distance_one_list | NPT_F | 1.9e-10 | 2.9e-05 | - | - | right | right |
| hbonds_distance_z | NVE | 1.7e-10 | 7.0e-05 | 0.0e+00 | 2.8e-04 | right | right |
| hbonds_distance_z | NVT | 1.8e-10 | 5.0e-05 | 0.0e+00 | 2.7e-04 | right | right |
| hbonds_distance_z | NPT_I | 1.8e-10 | 7.0e-05 | 1.0e-09 | 1.6e-02 | right | right |
| hbonds_distance_z | NPT_F | 1.8e-10 | 7.2e-05 | 1.0e-09 | 1.3e-02 | right | right |
| hbonds_distance_z_across | NVE | 1.7e-10 | 7.0e-05 | 0.0e+00 | 2.0e+03 | differs from hbonds_distance_z_one_list | differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NVT | 1.8e-10 | 5.0e-05 | 0.0e+00 | 1.7e+03 | differs from hbonds_distance_z_one_list | differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NPT_I | 1.9e-03 | 2.6e-04 | 3.4e-04 | 5.7e+04 | constraint not fulfilled; differs from hbonds_distance_z_one_list | constraint not fulfilled; differs from hbonds_distance_z_one_list |
| hbonds_distance_z_across | NPT_F | 2.4e-03 | 4.3e-04 | 4.7e-04 | 5.8e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_z_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_z_one_list |
| hbonds_distance_z_one_list | NVE | 1.7e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_z_one_list | NVT | 1.8e-10 | 5.0e-05 | - | - | right | right |
| hbonds_distance_z_one_list | NPT_I | 1.8e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_z_one_list | NPT_F | 1.8e-10 | 7.2e-05 | - | - | right | right |
| hbonds_centres_of_mass | NVE | 2.0e-10 | 7.0e-05 | 0.0e+00 | 4.0e-04 | right | right |
| hbonds_centres_of_mass | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 3.0e-04 | right | right |
| hbonds_centres_of_mass | NPT_I | 1.9e-10 | 7.0e-05 | 1.0e-09 | 4.0e-03 | right | right |
| hbonds_centres_of_mass | NPT_F | 1.8e-10 | 7.1e-05 | 0.0e+00 | 3.2e-04 | right | right |
| hbonds_centres_of_mass_across | NVE | 2.0e-10 | 7.0e-05 | 0.0e+00 | 1.9e+02 | differs from hbonds_centres_of_mass_one_list | differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 1.3e+02 | differs from hbonds_centres_of_mass_one_list | differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NPT_I | 5.9e-04 | 7.1e-05 | 1.4e-04 | 1.1e+03 | constraint not fulfilled; differs from hbonds_centres_of_mass_one_list | constraint not fulfilled; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_across | NPT_F | 3.5e-03 | 2.4e-04 | 1.4e-04 | 6.8e+03 | constraint not fulfilled; differs from hbonds_centres_of_mass_one_list | constraint not fulfilled; differs from hbonds_centres_of_mass_one_list |
| hbonds_centres_of_mass_one_list | NVE | 2.0e-10 | 7.0e-05 | - | - | right | right |
| hbonds_centres_of_mass_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_centres_of_mass_one_list | NPT_I | 1.8e-10 | 7.0e-05 | - | - | right | right |
| hbonds_centres_of_mass_one_list | NPT_F | 1.8e-10 | 7.1e-05 | - | - | right | right |
| hbonds_two_distances | NVE | 1.9e-10 | 7.1e-05 | 0.0e+00 | 1.5e-03 | right | right |
| hbonds_two_distances | NVT | 2.0e-10 | 5.2e-05 | 0.0e+00 | 1.0e-03 | right | right |
| hbonds_two_distances | NPT_I | 1.9e-10 | 7.2e-05 | 0.0e+00 | 2.9e-02 | right | right |
| hbonds_two_distances | NPT_F | 1.8e-10 | 7.2e-05 | 0.0e+00 | 1.7e-02 | right | right |
| hbonds_two_distances_across | NVE | 1.9e-10 | 7.1e-05 | 0.0e+00 | 8.4e+02 | differs from hbonds_two_distances_one_list | differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NVT | 2.0e-10 | 5.2e-05 | 0.0e+00 | 7.5e+02 | differs from hbonds_two_distances_one_list | differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NPT_I | 6.8e-04 | 9.8e-05 | 1.3e-04 | 1.9e+03 | constraint not fulfilled; differs from hbonds_two_distances_one_list | constraint not fulfilled; differs from hbonds_two_distances_one_list |
| hbonds_two_distances_across | NPT_F | 3.4e-03 | 2.5e-03 | 1.4e-03 | 2.4e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_two_distances_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_two_distances_one_list |
| hbonds_two_distances_one_list | NVE | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_two_distances_one_list | NVT | 2.0e-10 | 5.2e-05 | - | - | right | right |
| hbonds_two_distances_one_list | NPT_I | 2.1e-10 | 7.2e-05 | - | - | right | right |
| hbonds_two_distances_one_list | NPT_F | 1.9e-10 | 7.2e-05 | - | - | right | right |
| hbonds_distance_difference | NVE | 1.8e-10 | 7.1e-05 | 0.0e+00 | 3.1e-04 | right | right |
| hbonds_distance_difference | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 1.5e-04 | right | right |
| hbonds_distance_difference | NPT_I | 1.9e-10 | 7.1e-05 | 1.0e-09 | 1.6e-02 | right | right |
| hbonds_distance_difference | NPT_F | 2.2e-10 | 7.2e-05 | 0.0e+00 | 5.0e-03 | right | right |
| hbonds_distance_difference_across | NVE | 1.8e-10 | 7.1e-05 | 0.0e+00 | 1.5e+03 | differs from hbonds_distance_difference_one_list | differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 1.6e+03 | differs from hbonds_distance_difference_one_list | differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NPT_I | 7.0e-04 | 2.7e-04 | 1.6e-04 | 4.0e+03 | constraint not fulfilled; differs from hbonds_distance_difference_one_list | constraint not fulfilled; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_across | NPT_F | 1.5e-03 | 6.7e-04 | 6.4e-04 | 1.1e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_difference_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_distance_difference_one_list |
| hbonds_distance_difference_one_list | NVE | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_distance_difference_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_distance_difference_one_list | NPT_I | 2.0e-10 | 7.1e-05 | - | - | right | right |
| hbonds_distance_difference_one_list | NPT_F | 2.2e-10 | 7.2e-05 | - | - | right | right |
| hbonds_angle | NVE | 1.7e-10 | 7.0e-05 | 0.0e+00 | 2.4e-04 | right | right |
| hbonds_angle | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 4.9e-04 | right | right |
| hbonds_angle | NPT_I | 1.8e-10 | 7.1e-05 | 0.0e+00 | 1.7e-02 | right | right |
| hbonds_angle | NPT_F | 1.8e-10 | 7.1e-05 | 1.0e-09 | 8.7e-03 | right | right |
| hbonds_angle_across | NVE | 1.7e-10 | 7.0e-05 | 0.0e+00 | 2.3e+03 | differs from hbonds_angle_one_list | differs from hbonds_angle_one_list |
| hbonds_angle_across | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 2.1e+03 | differs from hbonds_angle_one_list | differs from hbonds_angle_one_list |
| hbonds_angle_across | NPT_I | 9.4e-04 | 4.4e-04 | 7.9e-04 | 6.4e+04 | constraint not fulfilled; conserved quantity changes; differs from hbonds_angle_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_angle_one_list |
| hbonds_angle_across | NPT_F | 2.2e-03 | 7.4e-04 | 6.1e-04 | 1.2e+05 | constraint not fulfilled; conserved quantity changes; differs from hbonds_angle_one_list | constraint not fulfilled; conserved quantity changes; differs from hbonds_angle_one_list |
| hbonds_angle_one_list | NVE | 1.7e-10 | 7.0e-05 | - | - | right | right |
| hbonds_angle_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_angle_one_list | NPT_I | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_angle_one_list | NPT_F | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_torsion | NVE | 1.0e-08 | 6.8e-05 | 1.0e-09 | 4.2e-03 | right | right |
| hbonds_torsion | NVT | 1.0e-08 | 5.1e-05 | 1.0e-09 | 3.9e-03 | right | right |
| hbonds_torsion | NPT_I | 8.3e-09 | 7.0e-05 | 1.0e-09 | 2.0e-02 | right | right |
| hbonds_torsion | NPT_F | 1.0e-08 | 7.1e-05 | 1.0e-09 | 8.2e-03 | right | right |
| hbonds_torsion_across | NVE | 1.0e-08 | 6.8e-05 | 1.0e-09 | 8.5e+01 | differs from hbonds_torsion_one_list | differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NVT | 1.0e-08 | 5.1e-05 | 1.0e-09 | 9.4e+01 | differs from hbonds_torsion_one_list | differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NPT_I | 6.2e-05 | 6.6e-05 | 3.4e-06 | 2.8e+02 | constraint not fulfilled; differs from hbonds_torsion_one_list | constraint not fulfilled; differs from hbonds_torsion_one_list |
| hbonds_torsion_across | NPT_F | 1.3e-03 | 1.6e-04 | 1.3e-04 | 1.4e+03 | constraint not fulfilled; differs from hbonds_torsion_one_list | constraint not fulfilled; differs from hbonds_torsion_one_list |
| hbonds_torsion_one_list | NVE | 1.0e-08 | 6.8e-05 | - | - | right | right |
| hbonds_torsion_one_list | NVT | 1.0e-08 | 5.1e-05 | - | - | right | right |
| hbonds_torsion_one_list | NPT_I | 9.6e-09 | 7.0e-05 | - | - | right | right |
| hbonds_torsion_one_list | NPT_F | 7.9e-09 | 7.1e-05 | - | - | right | right |
| hbonds_g3x3 | NVE | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_g3x3 | NVT | 1.9e-10 | 5.2e-05 | - | - | right | right |
| hbonds_g3x3 | NPT_I | 2.2e-10 | 7.3e-05 | - | - | right | right |
| hbonds_g3x3 | NPT_F | 2.3e-10 | 7.2e-05 | - | - | right | right |
| g3x3_g3x3 | NVE | 2.4e-10 | 1.5e-05 | - | - | right | right |
| g3x3_g3x3 | NVT | 2.3e-10 | 1.2e-05 | - | - | right | right |
| g3x3_g3x3 | NPT_I | 2.1e-10 | 1.0e-05 | - | - | right | right |
| g3x3_g3x3 | NPT_F | 2.0e-10 | 7.7e-06 | - | - | right | right |

## + periodic images, cell motion (all fixes)

| system | ensemble | constraint error | conserved quantity (Ha) | difference: conserved quantity (Ha) | difference: pressure (bar) | 1 rank | 2 ranks |
|---|---|---|---|---|---|---|---|
| flexible | NVE | 0.0e+00 | 5.4e-04 | - | - | right | right |
| flexible | NVT | 0.0e+00 | 2.2e-04 | - | - | right | right |
| flexible | NPT_I | 0.0e+00 | 3.3e-04 | - | - | right | right |
| flexible | NPT_F | 0.0e+00 | 2.4e-04 | - | - | right | right |
| hbonds | NVE | 2.2e-10 | 7.0e-05 | - | - | right | right |
| hbonds | NVT | 1.8e-10 | 5.0e-05 | - | - | right | right |
| hbonds | NPT_I | 1.9e-10 | 7.0e-05 | - | - | right | right |
| hbonds | NPT_F | 1.9e-10 | 6.9e-05 | - | - | right | right |
| g3x3 | NVE | 2.1e-10 | 1.5e-05 | - | - | right | right |
| g3x3 | NVT | 1.9e-10 | 1.2e-05 | - | - | right | right |
| g3x3 | NPT_I | 2.2e-10 | 1.1e-05 | - | - | right | right |
| g3x3 | NPT_F | 1.9e-10 | 8.0e-06 | - | - | right | right |
| g4x6 | NVE | 2.1e-10 | 2.0e-05 | 0.0e+00 | 7.0e-03 | right | right |
| g4x6 | NVT | 1.9e-10 | 1.8e-05 | 1.0e-09 | 5.0e-03 | right | right |
| g4x6 | NPT_I | 2.0e-10 | 1.4e-05 | 1.0e-09 | 1.7e-02 | right | right |
| g4x6 | NPT_F | 2.0e-10 | 1.9e-05 | 1.0e-09 | 9.1e-03 | right | right |
| g3x3_as_3_collective | NVE | 2.3e-10 | 1.5e-05 | 1.0e-09 | 8.7e-03 | right | right |
| g3x3_as_3_collective | NVT | 2.2e-10 | 1.2e-05 | 1.0e-09 | 3.4e-03 | right | right |
| g3x3_as_3_collective | NPT_I | 2.1e-10 | 1.1e-05 | 1.0e-09 | 2.1e-02 | right | right |
| g3x3_as_3_collective | NPT_F | 2.0e-10 | 8.0e-06 | 1.0e-09 | 4.5e-03 | right | right |
| g4x6_as_6_collective | NVE | 2.6e-10 | 2.0e-05 | 0.0e+00 | 7.0e-03 | right | right |
| g4x6_as_6_collective | NVT | 2.4e-10 | 1.8e-05 | 1.0e-09 | 5.0e-03 | right | right |
| g4x6_as_6_collective | NPT_I | 2.2e-10 | 1.4e-05 | 1.0e-09 | 1.7e-02 | right | right |
| g4x6_as_6_collective | NPT_F | 2.2e-10 | 1.9e-05 | 1.0e-09 | 9.1e-03 | right | right |
| hbonds_ions | NVE | 1.8e-10 | 5.4e-05 | - | - | right | right |
| hbonds_ions | NVT | 2.0e-10 | 1.0e-04 | - | - | right | right |
| hbonds_ions | NPT_I | 1.8e-10 | 6.0e-05 | - | - | right | right |
| hbonds_ions | NPT_F | 1.8e-10 | 6.2e-05 | - | - | right | right |
| g3x3_ions | NVE | 2.3e-10 | 3.4e-05 | - | - | right | right |
| g3x3_ions | NVT | 2.2e-10 | 3.0e-05 | - | - | right | right |
| g3x3_ions | NPT_I | 2.1e-10 | 2.9e-05 | - | - | right | right |
| g3x3_ions | NPT_F | 2.6e-10 | 3.0e-05 | - | - | right | right |
| flexible_distance | NVE | 1.2e-10 | 5.3e-04 | - | - | right | right |
| flexible_distance | NVT | 1.5e-10 | 2.2e-04 | - | - | right | right |
| flexible_distance | NPT_I | 1.3e-10 | 3.3e-04 | - | - | right | right |
| flexible_distance | NPT_F | 1.4e-10 | 2.3e-04 | - | - | right | right |
| flexible_distance_across | NVE | 1.2e-10 | 5.3e-04 | 0.0e+00 | 1.5e-08 | right | right |
| flexible_distance_across | NVT | 1.5e-10 | 2.2e-04 | 0.0e+00 | 2.4e-08 | right | right |
| flexible_distance_across | NPT_I | 1.6e-10 | 3.3e-04 | 0.0e+00 | 2.1e-08 | right | right |
| flexible_distance_across | NPT_F | 1.5e-10 | 2.3e-04 | 0.0e+00 | 6.7e-08 | right | right |
| hbonds_distance | NVE | 1.9e-10 | 7.0e-05 | 0.0e+00 | 1.4e-03 | right | right |
| hbonds_distance | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 1.1e-03 | right | right |
| hbonds_distance | NPT_I | 1.9e-10 | 7.0e-05 | 0.0e+00 | 1.9e-02 | right | right |
| hbonds_distance | NPT_F | 1.9e-10 | 7.0e-05 | 0.0e+00 | 1.1e-02 | right | right |
| hbonds_distance_across | NVE | 1.9e-10 | 7.0e-05 | 0.0e+00 | 1.4e-03 | right | right |
| hbonds_distance_across | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 1.1e-03 | right | right |
| hbonds_distance_across | NPT_I | 1.9e-10 | 7.0e-05 | 0.0e+00 | 1.9e-02 | right | right |
| hbonds_distance_across | NPT_F | 1.9e-10 | 7.0e-05 | 0.0e+00 | 1.1e-02 | right | right |
| hbonds_distance_one_list | NVE | 1.9e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_distance_one_list | NPT_I | 1.8e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_one_list | NPT_F | 1.8e-10 | 7.0e-05 | - | - | right | right |
| g3x3_distance | NVE | 2.0e-10 | 1.6e-05 | 0.0e+00 | 5.0e-03 | right | right |
| g3x3_distance | NVT | 2.0e-10 | 1.2e-05 | 1.0e-09 | 2.0e-03 | right | right |
| g3x3_distance | NPT_I | 2.0e-10 | 1.1e-05 | 1.0e-09 | 2.0e-02 | right | right |
| g3x3_distance | NPT_F | 2.0e-10 | 8.1e-06 | 1.0e-09 | 7.5e-03 | right | right |
| g3x3_distance_across | NVE | 2.0e-10 | 1.6e-05 | 0.0e+00 | 5.0e-03 | right | right |
| g3x3_distance_across | NVT | 2.0e-10 | 1.2e-05 | 1.0e-09 | 2.0e-03 | right | right |
| g3x3_distance_across | NPT_I | 2.0e-10 | 1.1e-05 | 1.0e-09 | 2.0e-02 | right | right |
| g3x3_distance_across | NPT_F | 2.0e-10 | 8.1e-06 | 1.0e-09 | 7.5e-03 | right | right |
| g3x3_distance_one_list | NVE | 2.0e-10 | 1.6e-05 | - | - | right | right |
| g3x3_distance_one_list | NVT | 2.0e-10 | 1.2e-05 | - | - | right | right |
| g3x3_distance_one_list | NPT_I | 2.0e-10 | 1.1e-05 | - | - | right | right |
| g3x3_distance_one_list | NPT_F | 2.0e-10 | 8.1e-06 | - | - | right | right |
| g4x6_distance | NVE | 2.0e-10 | 2.0e-05 | 1.0e-09 | 5.5e-03 | right | right |
| g4x6_distance | NVT | 2.1e-10 | 1.8e-05 | 1.0e-09 | 6.0e-03 | right | right |
| g4x6_distance | NPT_I | 2.1e-10 | 1.4e-05 | 1.0e-09 | 2.0e-03 | right | right |
| g4x6_distance | NPT_F | 2.1e-10 | 1.8e-05 | 1.0e-09 | 3.8e-03 | right | right |
| g4x6_distance_across | NVE | 2.0e-10 | 2.0e-05 | 1.0e-09 | 5.5e-03 | right | right |
| g4x6_distance_across | NVT | 2.1e-10 | 1.8e-05 | 1.0e-09 | 6.0e-03 | right | right |
| g4x6_distance_across | NPT_I | 2.1e-10 | 1.4e-05 | 1.0e-09 | 2.0e-03 | right | right |
| g4x6_distance_across | NPT_F | 2.1e-10 | 1.8e-05 | 1.0e-09 | 3.8e-03 | right | right |
| g4x6_distance_one_list | NVE | 2.1e-10 | 2.0e-05 | - | - | right | right |
| g4x6_distance_one_list | NVT | 2.1e-10 | 1.8e-05 | - | - | right | right |
| g4x6_distance_one_list | NPT_I | 2.1e-10 | 1.4e-05 | - | - | right | right |
| g4x6_distance_one_list | NPT_F | 2.2e-10 | 1.8e-05 | - | - | right | right |
| hbonds_ions_distance | NVE | 1.8e-10 | 5.4e-05 | 0.0e+00 | 3.5e-04 | right | right |
| hbonds_ions_distance | NVT | 1.8e-10 | 1.0e-04 | 0.0e+00 | 3.6e-04 | right | right |
| hbonds_ions_distance | NPT_I | 2.2e-10 | 6.0e-05 | 1.0e-09 | 2.7e-03 | right | right |
| hbonds_ions_distance | NPT_F | 1.9e-10 | 6.2e-05 | 1.0e-09 | 5.7e-04 | right | right |
| hbonds_ions_distance_across | NVE | 1.8e-10 | 5.4e-05 | 0.0e+00 | 3.5e-04 | right | right |
| hbonds_ions_distance_across | NVT | 1.8e-10 | 1.0e-04 | 0.0e+00 | 3.6e-04 | right | right |
| hbonds_ions_distance_across | NPT_I | 2.2e-10 | 6.0e-05 | 1.0e-09 | 2.7e-03 | right | right |
| hbonds_ions_distance_across | NPT_F | 1.9e-10 | 6.2e-05 | 1.0e-09 | 5.7e-04 | right | right |
| hbonds_ions_distance_one_list | NVE | 1.8e-10 | 5.4e-05 | - | - | right | right |
| hbonds_ions_distance_one_list | NVT | 1.8e-10 | 1.0e-04 | - | - | right | right |
| hbonds_ions_distance_one_list | NPT_I | 2.2e-10 | 6.0e-05 | - | - | right | right |
| hbonds_ions_distance_one_list | NPT_F | 1.7e-10 | 6.2e-05 | - | - | right | right |
| g3x3_ions_distance | NVE | 2.1e-10 | 3.4e-05 | 1.0e-09 | 2.1e-03 | right | right |
| g3x3_ions_distance | NVT | 2.0e-10 | 2.9e-05 | 1.0e-09 | 1.3e-03 | right | right |
| g3x3_ions_distance | NPT_I | 2.3e-10 | 2.9e-05 | 1.0e-09 | 1.3e-02 | right | right |
| g3x3_ions_distance | NPT_F | 1.9e-10 | 2.9e-05 | 0.0e+00 | 1.8e-02 | right | right |
| g3x3_ions_distance_across | NVE | 2.1e-10 | 3.4e-05 | 1.0e-09 | 2.1e-03 | right | right |
| g3x3_ions_distance_across | NVT | 2.0e-10 | 2.9e-05 | 1.0e-09 | 1.3e-03 | right | right |
| g3x3_ions_distance_across | NPT_I | 2.3e-10 | 2.9e-05 | 1.0e-09 | 1.3e-02 | right | right |
| g3x3_ions_distance_across | NPT_F | 1.9e-10 | 2.9e-05 | 0.0e+00 | 1.8e-02 | right | right |
| g3x3_ions_distance_one_list | NVE | 1.9e-10 | 3.4e-05 | - | - | right | right |
| g3x3_ions_distance_one_list | NVT | 1.7e-10 | 2.9e-05 | - | - | right | right |
| g3x3_ions_distance_one_list | NPT_I | 1.7e-10 | 2.9e-05 | - | - | right | right |
| g3x3_ions_distance_one_list | NPT_F | 1.9e-10 | 2.9e-05 | - | - | right | right |
| hbonds_distance_z | NVE | 1.7e-10 | 7.0e-05 | 0.0e+00 | 2.8e-04 | right | right |
| hbonds_distance_z | NVT | 1.8e-10 | 5.0e-05 | 0.0e+00 | 2.7e-04 | right | right |
| hbonds_distance_z | NPT_I | 2.0e-10 | 7.1e-05 | 1.0e-09 | 1.6e-02 | right | right |
| hbonds_distance_z | NPT_F | 1.8e-10 | 7.1e-05 | 1.0e-09 | 1.5e-02 | right | right |
| hbonds_distance_z_across | NVE | 1.7e-10 | 7.0e-05 | 0.0e+00 | 2.8e-04 | right | right |
| hbonds_distance_z_across | NVT | 1.8e-10 | 5.0e-05 | 0.0e+00 | 2.7e-04 | right | right |
| hbonds_distance_z_across | NPT_I | 2.0e-10 | 7.1e-05 | 1.0e-09 | 1.6e-02 | right | right |
| hbonds_distance_z_across | NPT_F | 1.8e-10 | 7.1e-05 | 1.0e-09 | 1.5e-02 | right | right |
| hbonds_distance_z_one_list | NVE | 1.7e-10 | 7.0e-05 | - | - | right | right |
| hbonds_distance_z_one_list | NVT | 1.8e-10 | 5.0e-05 | - | - | right | right |
| hbonds_distance_z_one_list | NPT_I | 1.8e-10 | 7.1e-05 | - | - | right | right |
| hbonds_distance_z_one_list | NPT_F | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_centres_of_mass | NVE | 2.0e-10 | 7.0e-05 | 0.0e+00 | 4.0e-04 | right | right |
| hbonds_centres_of_mass | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 3.0e-04 | right | right |
| hbonds_centres_of_mass | NPT_I | 1.8e-10 | 7.1e-05 | 0.0e+00 | 3.9e-03 | right | right |
| hbonds_centres_of_mass | NPT_F | 1.9e-10 | 7.0e-05 | 0.0e+00 | 3.3e-04 | right | right |
| hbonds_centres_of_mass_across | NVE | 2.0e-10 | 7.0e-05 | 0.0e+00 | 4.0e-04 | right | right |
| hbonds_centres_of_mass_across | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 3.0e-04 | right | right |
| hbonds_centres_of_mass_across | NPT_I | 1.8e-10 | 7.1e-05 | 0.0e+00 | 3.9e-03 | right | right |
| hbonds_centres_of_mass_across | NPT_F | 1.9e-10 | 7.0e-05 | 0.0e+00 | 3.3e-04 | right | right |
| hbonds_centres_of_mass_one_list | NVE | 2.0e-10 | 7.0e-05 | - | - | right | right |
| hbonds_centres_of_mass_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_centres_of_mass_one_list | NPT_I | 2.0e-10 | 7.1e-05 | - | - | right | right |
| hbonds_centres_of_mass_one_list | NPT_F | 1.9e-10 | 7.0e-05 | - | - | right | right |
| hbonds_two_distances | NVE | 1.9e-10 | 7.1e-05 | 0.0e+00 | 1.5e-03 | right | right |
| hbonds_two_distances | NVT | 2.0e-10 | 5.2e-05 | 0.0e+00 | 1.0e-03 | right | right |
| hbonds_two_distances | NPT_I | 1.8e-10 | 7.2e-05 | 1.0e-09 | 2.7e-02 | right | right |
| hbonds_two_distances | NPT_F | 1.9e-10 | 7.1e-05 | 0.0e+00 | 1.6e-02 | right | right |
| hbonds_two_distances_across | NVE | 1.9e-10 | 7.1e-05 | 0.0e+00 | 1.5e-03 | right | right |
| hbonds_two_distances_across | NVT | 2.0e-10 | 5.2e-05 | 0.0e+00 | 1.0e-03 | right | right |
| hbonds_two_distances_across | NPT_I | 1.8e-10 | 7.2e-05 | 1.0e-09 | 2.7e-02 | right | right |
| hbonds_two_distances_across | NPT_F | 1.9e-10 | 7.1e-05 | 0.0e+00 | 1.6e-02 | right | right |
| hbonds_two_distances_one_list | NVE | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_two_distances_one_list | NVT | 2.0e-10 | 5.2e-05 | - | - | right | right |
| hbonds_two_distances_one_list | NPT_I | 1.8e-10 | 7.2e-05 | - | - | right | right |
| hbonds_two_distances_one_list | NPT_F | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_distance_difference | NVE | 1.8e-10 | 7.1e-05 | 0.0e+00 | 3.1e-04 | right | right |
| hbonds_distance_difference | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 1.5e-04 | right | right |
| hbonds_distance_difference | NPT_I | 1.9e-10 | 7.1e-05 | 0.0e+00 | 1.6e-02 | right | right |
| hbonds_distance_difference | NPT_F | 2.3e-10 | 7.0e-05 | 0.0e+00 | 4.0e-03 | right | right |
| hbonds_distance_difference_across | NVE | 1.8e-10 | 7.1e-05 | 0.0e+00 | 3.1e-04 | right | right |
| hbonds_distance_difference_across | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 1.5e-04 | right | right |
| hbonds_distance_difference_across | NPT_I | 1.8e-10 | 7.1e-05 | 0.0e+00 | 1.6e-02 | right | right |
| hbonds_distance_difference_across | NPT_F | 2.0e-10 | 7.0e-05 | 0.0e+00 | 4.0e-03 | right | right |
| hbonds_distance_difference_one_list | NVE | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_distance_difference_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_distance_difference_one_list | NPT_I | 1.8e-10 | 7.1e-05 | - | - | right | right |
| hbonds_distance_difference_one_list | NPT_F | 1.9e-10 | 7.0e-05 | - | - | right | right |
| hbonds_angle | NVE | 1.7e-10 | 7.0e-05 | 0.0e+00 | 2.4e-04 | right | right |
| hbonds_angle | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 4.9e-04 | right | right |
| hbonds_angle | NPT_I | 1.8e-10 | 7.1e-05 | 0.0e+00 | 1.6e-02 | right | right |
| hbonds_angle | NPT_F | 1.9e-10 | 7.0e-05 | 1.0e-09 | 9.2e-03 | right | right |
| hbonds_angle_across | NVE | 1.7e-10 | 7.0e-05 | 0.0e+00 | 2.4e-04 | right | right |
| hbonds_angle_across | NVT | 1.9e-10 | 5.1e-05 | 0.0e+00 | 4.9e-04 | right | right |
| hbonds_angle_across | NPT_I | 1.8e-10 | 7.1e-05 | 0.0e+00 | 1.6e-02 | right | right |
| hbonds_angle_across | NPT_F | 1.9e-10 | 7.0e-05 | 1.0e-09 | 9.2e-03 | right | right |
| hbonds_angle_one_list | NVE | 1.7e-10 | 7.0e-05 | - | - | right | right |
| hbonds_angle_one_list | NVT | 1.9e-10 | 5.1e-05 | - | - | right | right |
| hbonds_angle_one_list | NPT_I | 1.8e-10 | 7.1e-05 | - | - | right | right |
| hbonds_angle_one_list | NPT_F | 1.9e-10 | 7.0e-05 | - | - | right | right |
| hbonds_torsion | NVE | 1.0e-08 | 6.8e-05 | 1.0e-09 | 4.2e-03 | right | right |
| hbonds_torsion | NVT | 1.0e-08 | 5.1e-05 | 1.0e-09 | 3.9e-03 | right | right |
| hbonds_torsion | NPT_I | 8.4e-09 | 7.0e-05 | 1.0e-09 | 2.0e-02 | right | right |
| hbonds_torsion | NPT_F | 9.5e-09 | 7.0e-05 | 1.0e-09 | 9.1e-03 | right | right |
| hbonds_torsion_across | NVE | 1.0e-08 | 6.8e-05 | 1.0e-09 | 4.2e-03 | right | right |
| hbonds_torsion_across | NVT | 1.0e-08 | 5.1e-05 | 1.0e-09 | 3.9e-03 | right | right |
| hbonds_torsion_across | NPT_I | 8.4e-09 | 7.0e-05 | 1.0e-09 | 2.0e-02 | right | right |
| hbonds_torsion_across | NPT_F | 9.5e-09 | 7.0e-05 | 1.0e-09 | 9.1e-03 | right | right |
| hbonds_torsion_one_list | NVE | 1.0e-08 | 6.8e-05 | - | - | right | right |
| hbonds_torsion_one_list | NVT | 1.0e-08 | 5.1e-05 | - | - | right | right |
| hbonds_torsion_one_list | NPT_I | 9.3e-09 | 7.0e-05 | - | - | right | right |
| hbonds_torsion_one_list | NPT_F | 1.1e-08 | 7.0e-05 | - | - | right | right |
| hbonds_g3x3 | NVE | 1.9e-10 | 7.1e-05 | - | - | right | right |
| hbonds_g3x3 | NVT | 1.9e-10 | 5.2e-05 | - | - | right | right |
| hbonds_g3x3 | NPT_I | 2.1e-10 | 7.3e-05 | - | - | right | right |
| hbonds_g3x3 | NPT_F | 2.0e-10 | 7.0e-05 | - | - | right | right |
| g3x3_g3x3 | NVE | 2.4e-10 | 1.5e-05 | - | - | right | right |
| g3x3_g3x3 | NVT | 2.3e-10 | 1.2e-05 | - | - | right | right |
| g3x3_g3x3 | NPT_I | 2.1e-10 | 1.0e-05 | - | - | right | right |
| g3x3_g3x3 | NPT_F | 2.0e-10 | 7.7e-06 | - | - | right | right |
