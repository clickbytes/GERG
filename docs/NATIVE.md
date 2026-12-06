# The native compute framework

**Status: proposal.** Two choices are the author's and open: the ABI of assembly (T-0003) and the language of the core (T-0004). This document assumes the recommended answers (System V; C17 with NASM and CUDA) and marks where the other answer would change it.

The aim the author stated is a multiprocessor framework with hand-written assembly. The design below makes assembly one backend of each kernel, admitted where a measurement shows it wins, and keeps scheduling, memory and orchestration in C, where assembly gains nothing. Nothing native is needed before stage A05 (ROADMAP.md): the first experiments run on scenes of a few cells.

## 1. The machine

Read on 2026-12-06 (journal/2026-12-06.md). Figures marked *spec* are from vendor specifications and those marked *est.* are computed here from specifications (clock rates, widths of vector units, transfer rates); none is measured. T-0008 measures them.

| Part | Fact | Consequence |
| --- | --- | --- |
| CPU | Intel Core i5-12600K: 6 performance cores and 4 efficiency cores, 16 threads | cores of two speeds: a static split of work leaves the fast cores idle |
| SIMD | AVX2 and FMA present, AVX-512 absent (CPUID, gcc `__builtin_cpu_supports`) | 256-bit vectors; compiler intrinsics reach them |
| OS | Windows 10 IoT Enterprise LTSC 2021 | no full support of Intel Thread Director, which Intel documents for Windows 11 (not tested here): a heavy thread may land on an efficiency core |
| Memory | 128 GB DDR4, configured at 3000 MT/s, dual channel | about 48 GB/s peak *est.* (2 channels x 8 bytes x 3000 MT/s; the module reports 2400 as its rated speed); measured value pending |
| GPU | NVIDIA RTX 3070 Ti, 8 GB, PCIe 4.0 x16, driver 595.71 | about 608 GB/s and about 21.7 TFLOPS FP32 *spec*; FP64 at 1/64 of FP32 |
| CUDA | toolkit 13.4 (nvcc), driver supports 13.2 | the driver refuses PTX from the newer toolkit (found by BABE's CUDA spike): compile to machine code for `sm_86` |
| Tools | nasm, gcc (Strawberry), clang, cmake, ninja, nvcc; WSL2 with Ubuntu 24.04 | both ABIs can be built on this machine |

## 2. Why assembly is a backend and not the framework

1. **Most kernels here are bound by memory, not by arithmetic.** Projection to PPV, extinction scans and reductions do less than one operation per byte; the CPU becomes bound by arithmetic only above about 25 operations per byte (*est.*: about 1 TFLOPS FP32 at about 40 GB/s). No instruction sequence makes memory faster.
2. **The two speeds of cores are a scheduling problem.** A shared counter of chunks (`atomic_fetch_add`, which compiles to `lock xadd`) balances them; writing that instruction by hand changes nothing.
3. **Two calling conventions.** System V and Win64 differ in argument registers, callee-saved registers and shadow space; every assembly routine is written per ABI (T-0003).
4. **Gradients.** Inference by HMC or NUTS needs the adjoint of every operator; each assembly kernel needs its adjoint written and tested by hand.
5. **Where assembly can win** is a kernel bound by arithmetic: synthesis of line profiles (Gaussian, and above all Voigt through the Faddeeva function), where a hand-scheduled polynomial with FMA may beat a compiler. That is the first candidate.

## 3. Layout

```text
native/
  include/andromeda/ak.h        the C ABI: context, arguments, kernel descriptor, errors
  runtime/
    pool.c                      thread pool; chunks taken from one atomic counter
    arena.c                     aligned (64 B) allocation, structure of arrays, no allocation in hot loops
    affinity.c                  optional pinning to performance cores, for benchmarks only
    reduce.c                    deterministic reductions (section 5)
  kernels/<name>/
    ref.c                       scalar C reference: the native authority, after the Python oracle
    avx2.c                      intrinsics
    sysv.asm                    NASM, System V (T-0003), only past the gate of section 6
    cuda.cu                     CUDA, compiled for sm_86
  dispatch/dispatch.c           CPUID, choice of backend, override by environment variable or flag
  conformance/                  every backend against ref.c and against the Python oracle
  bench/                        frozen benchmarks, the roofline, the full cost including transfers
  CMakeLists.txt                Ninja; one build per ABI; Release with debug info
```

Python calls the library through `ctypes` (or `cffi`), with arrays passed as pointers and shapes; numpy arrays are used without a copy where their layout allows. Under the Rust answer of T-0004 the same layout holds with `rayon` for the pool, `core::arch` and `asm!` for kernels, and a C ABI exported for Python.

## 4. The kernel contract

```c
typedef struct ak_kernel {
    const char *name;                                   /* "ppv_project"                        */
    int  (*forward)(const ak_ctx *, const ak_args *);   /* y = H x                              */
    int  (*adjoint)(const ak_ctx *, const ak_args *);   /* x = H^T y                            */
    double flops_per_elem, bytes_per_elem;              /* for the roofline                     */
    ak_tolerance tol;                                   /* error contract against ref, set before the comparison */
} ak_kernel;
```

Every backend of every kernel passes, before it is used:

- agreement with `ref.c` and with the Python oracle within `tol`, on fixed cases, random cases with a seed, and adversarial cases: denormals, NaN under masks, empty lines of sight, lengths that are not a multiple of the vector width, unaligned tails;
- the dot-product test of the adjoint: |<Hx, y> - <x, H^T y>| within a bound fixed per kernel;
- determinism: the same output bit for bit with 1, 6, 10 and 16 threads, and with and without the efficiency cores.

## 5. Parallelism and determinism

- Work is cut into **fixed chunks** (for example 64 lines of sight) whose boundaries depend on the data only, never on the number of threads.
- Threads take chunks from **one atomic counter**: a fast core takes more chunks, a slow one fewer, and no static split leaves cores idle.
- Each chunk writes its partial result to **its own slot**; reductions run over the slots **in the order of the chunk index**. The result is identical whatever thread ran which chunk and however many threads ran.
- Scatter into velocity channels (projection) writes to buffers per chunk, merged in chunk order; no floating-point atomics.
- Sums that must be exact to the last digit use compensated summation in the reference; a backend is allowed a stated deviation, not an unstated one.

## 6. The gate for assembly

A hand-written backend of a kernel is admitted when, on the frozen benchmark of that kernel:

1. it passes the contract of section 4;
2. it is faster than the best intrinsics backend by at least a margin fixed before the measurement (proposed: 15 percent), as the median of a stated number of runs on the performance cores, with the full cost counted;
3. the kernel is bound by arithmetic on the roofline of T-0008; a kernel bound by memory is not a candidate.

A backend that misses the gate is kept as a recorded negative result (a claim with its measurement), not merged into the dispatch.

## 7. GPU

- A cube of about 5 GB takes about 0.12 s per pass from host memory on the CPU, and about 0.2 s only to cross PCIe to the GPU (*est.*, from the bandwidths above). The GPU wins when a chunk stays in its 8 GB for many passes, as in sampling or iterative fitting; the design streams chunks from host memory with pinned buffers and double buffering, as BABE does (BABE:D-0003).
- FP64 stays on the CPU, which is comparable or faster in FP64 on this machine (*est.*: about 0.5 TFLOPS from core widths and clocks, against about 0.34 for the GPU at 1/64 of its FP32 *spec*); the GPU computes in FP32 with compensated accumulation where the contract needs it.
- Kernels are compiled to `sm_86` machine code; PTX alone is refused by the current driver.

## 8. Order of work

1. **A00 to A04: no native code.** The kernel contract (forward, adjoint, dot-product test, tolerance) is defined in Python first, in `src/andromeda/`, so that the same tests later check the native backends.
2. **T-0008: the roofline of the machine.** STREAM triad on performance cores, efficiency cores and all threads; peak FMA in FP32 and FP64 per kind of core; GPU bandwidth and throughput; PCIe in both directions, pageable and pinned. A peak-FMA microbenchmark is the first assembly that has a purpose: it measures the ceiling every later claim of speed is compared with.
3. **From A05: profile, then `ref.c`, `avx2.c` and `cuda.cu`** for the kernels that the profile shows to dominate.
4. **Then assembly**, kernel by kernel, through the gate; the Voigt profile first.

## 9. Candidate kernels

| Kernel | Bound by | Backends planned | Assembly candidate |
| --- | --- | --- | --- |
| line profile synthesis (Gauss, Voigt) | arithmetic | ref, avx2, cuda | yes, first |
| projection PPP to PPV | memory, scatter | ref, avx2, cuda | no |
| extinction along the line of sight (scan) | memory | ref, avx2, cuda | unlikely |
| PSF and LSF convolution | FFT | FFTW, cuFFT | no: a library |
| emission epoch per voxel | trivial | ref | no |
| likelihood and its gradient | reduction | ref, avx2, cuda | later, if the profile says so |

## 10. Shared with other repositories

The framework starts inside ANDROMEDA. It becomes a repository of its own only when a second user appears: BABE's GPU backend (BABE:T-0005) or NOVA-X's frozen benchmark suite (stage X10 of its roadmap). ANDROMEDA's kernels may be offered to NOVA-X as benchmark rows with their strong baselines (docs/UPSTREAM.md).
