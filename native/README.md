# native

The native compute framework: a C library with replaceable backends per kernel (reference C, AVX2, NASM, CUDA). Designed in [docs/NATIVE.md](../docs/NATIVE.md); nothing is built before stage A05, except the roofline benchmarks of T-0008. The ABI of assembly (T-0003) and the language of the core (T-0004) are the author's open choices.
