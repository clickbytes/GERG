# Glossary

Short definitions of the terms used across the documents, for a reader who is not an astronomer, or not a programmer. The terms of the aim itself (PPV, PPP, SOL-R, environment, identifiable, line of inquiry, MCI, SSI, ESI, the four times) are defined once, in [HYPOTHESIS.md](../HYPOTHESIS.md), and are not repeated here.

## Astronomy

| Term | Meaning |
| --- | --- |
| M31 | the Andromeda galaxy, the nearest large spiral galaxy |
| light-year (ly), parsec (pc) | units of distance; 1 pc = 3.2616 ly; kpc = 1000 pc |
| arcsecond (arcsec, ″) | 1/3600 of a degree; the angular size of things on the sky |
| inclination | angle between the disc of a galaxy and the plane of the sky; 0 is face-on, 90 is edge-on |
| position angle | orientation of the major axis of the disc on the sky |
| systemic velocity | the radial velocity of the galaxy as a whole |
| redshift, blueshift, Doppler shift | change of wavelength of light by the motion of its source along the line of sight |
| radial velocity | the component of velocity along the line of sight; the only one a Doppler shift measures |
| spectral cube | a dataset with two coordinates on the sky and one of wavelength or velocity (PPV) |
| HI, 21 cm | neutral atomic hydrogen, observed by its radio line at 21 cm |
| CO | carbon monoxide; its lines trace molecular hydrogen, which is hard to see directly |
| HII region | gas ionised by young hot stars; [O II] and [O III] are lines of ionised oxygen in such gas |
| extinction | dimming of light by dust between the source and us; it depends on wavelength |
| rotation curve | the speed of rotation of a disc as a function of radius |
| tilted-ring model | a disc described as concentric rings, each with its own orientation and speed |
| kinematic distance | a distance inferred from a velocity and a model of rotation; often ambiguous |
| PSF, LSF | point spread function and line spread function: how an instrument blurs in space and in wavelength |
| selection function | the probability that an object is detected and catalogued, given its properties |
| crowding | blending of stars too close to separate at the instrument's resolution |
| Local Bubble | a cavity of hot, thin gas around the Sun, carved, in the standard account, by past supernovae |
| PHAT, PHAST | Hubble surveys of the northern and southern disc of M31, star by star |
| Gaia | the ESA mission measuring positions, distances and motions of stars of the Milky Way |
| light cone | the set of events whose light reaches the observer at one moment; farther parts are seen as they were earlier |

## Inference and validation

| Term | Meaning |
| --- | --- |
| forward model, observation operator H | the computation from a state of matter to the data an instrument would record |
| prior, posterior | what is assumed before the data, and what is believed after |
| ensemble | many states compatible with the data, instead of one |
| credible interval, coverage | an interval holding the truth with a stated probability; coverage is how often it does in tests |
| calibration | agreement between stated and actual coverage |
| inverse crime | testing a solver on data made by its own forward model, which hides modelling errors |
| negative control | a test whose correct outcome is "no effect", run to catch false positives |
| preregistration | fixing the prediction, metric and threshold before the result |
| holdout | data kept out of all tuning, used once to test |
| ablation | removing one part of a model to measure what it contributed |
| posterior predictive check | comparing data simulated from the posterior with the real data |
| Mahalanobis, Wasserstein distance | distances between a point and a distribution, and between two distributions |

## Computing

| Term | Meaning |
| --- | --- |
| kernel | a small, hot routine that does one computation over many elements |
| backend | one implementation of a kernel: reference C, AVX2, assembly, CUDA |
| adjoint, dot-product test | the transpose of a linear operator, and the test that checks it: <Hx, y> = <x, H^T y> |
| AVX2, FMA, AVX-512 | vector instruction sets of x86 CPUs; this machine has the first two |
| ABI, System V, Win64 | the calling convention between compiled routines; Linux and Windows use different ones |
| P-core, E-core | the performance and efficiency cores of a hybrid Intel CPU |
| roofline | the ceiling of speed set by memory bandwidth and by arithmetic throughput |
| SoA | structure of arrays: one array per field, the layout vector units prefer |
| PTX, SASS, sm_86 | NVIDIA's intermediate code, its machine code, and the machine code target of this GPU |

## The framework

| Term | Meaning |
| --- | --- |
| record | one file holding one claim, question, decision, task, source or iteration, with a permanent identifier |
| claim types | assumption (an input), observation, computation, theorem, conjecture |
| iteration | one question taken from a prediction to a decision, on one branch, ending in one release |
| exploration | work without a prediction; it makes questions, never claims (D-0006) |
| journal | the dated course of the work (D-0004) |
| qualified identifier | an identifier of another repository, written `MATTER:C-0028` |
