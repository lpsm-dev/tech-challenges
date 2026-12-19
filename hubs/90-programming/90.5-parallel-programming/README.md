# OpenMP labs

Start with the serial integral. Run the parallel version on the same machine and compare the estimates of π before comparing elapsed time. Both examples use the OpenMP timer.

```sh
for mode in serial parallel; do
  gcc -std=c11 -O2 -fopenmp "code/integral_solution_$mode.c" -lm -o "pi-$mode"
  "./pi-$mode"
done
```

Use GCC with OpenMP support. On macOS, substitute your versioned GNU compiler for `gcc`. The parallel sample sets its own thread count. Change `NUM_THREADS` and repeat the measurement. Where does adding threads stop helping?

- Inspect the [parallel loop](code/integral_solution_parallel.c). Each thread accumulates a partial sum before the reduction combines them.
- Compare [atomic updates](code/omp_atomic_exemple.c) with [single execution](code/omp_single_exemple.c).
- The historical `master` examples demonstrate older syntax. Recent compilers may warn about it. See the original [notes in Portuguese](diretivas.md).

Adapted from `parallel-programing` at `47930f0`. See [LICENSE](LICENSE).
