#!/bin/bash
# Run every input of inputs/cases.txt on 1 and 2 MPI ranks with one CP2K binary.
# Usage: run_all.sh <path of cp2k.psmp> <label: current_master | base | with_fix> <cores to use> [ranks, default "1 2"] [cases, regular expression]
# A run that has not ended after 60 s is stopped (exit code 124) and counts as "hangs".
# Output: outputs_<label>_np<ranks>/<case>.out, <case>-1.ener, <case>-1.cell, <case>-pos-1.xyz, <case>-1.stress, <case>.exit (exit code, seconds)
binary=$1
label=$2
cores=$3
here=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export binary here label

run_one() {
   case=$1
   ranks=$2
   dir=$here/outputs_${label}_np$ranks
   mkdir -p "$dir" && cd "$dir" || exit 1
   [ -f "$case.exit" ] && return
   ${BEFORE_EACH_RUN:-true}  # optional command, e.g. one that waits until the computer has free cores
   start=$(date +%s.%N)
   timeout 60 nice -n 10 mpirun --bind-to none -n "$ranks" "$binary" -i "../inputs/$case.inp" -o "$case.out" > "$case.stdout" 2>&1
   code=$?
   echo "$code $(echo "$(date +%s.%N) - $start" | bc)" > "$case.exit"
}
export -f run_one

for ranks in ${4:-1 2}; do
   parallel_runs=$((cores / ranks))
   [ "$parallel_runs" -lt 1 ] && parallel_runs=1
   grep -E "${5:-.}" "$here/inputs/cases.txt" | xargs -P "$parallel_runs" -I{} bash -c "run_one {} $ranks"
done
