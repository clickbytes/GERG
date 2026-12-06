# Models

**Status: proposal.** The reconstruction problem and the family of candidate models (named AMRM, Adaptive Matter Reconstruction Model, in the founding documents). None of the models is assumed to be better than another; each extension has to beat a simpler one on frozen tests (VALIDATION.md), and the programme may find that some do not.

## 1. The problem

The hidden state of matter in a region is a field

    M(x, y, z, t) = { density, temperature, velocity, composition, magnetic field, populations, ... }

with every component, its unit and its frame stated. Observations are

    O = H(M) + epsilon

where the observation operator H includes radiative transfer, the light cone, projection on the sky, the point and line spread functions (PSF, LSF), masks, background, noise and the selection function of each instrument. Inference is

    P(M | O)  proportional to  P(O | M) P(M)

The answer is an ensemble of states, or a posterior distribution, never one map chosen among many that fit. Where the data do not constrain a component, the posterior equals the prior there, and the programme reports that the component is not identifiable rather than a value.

## 2. Doppler, and what it does not give

    z_spectral = (lambda_obs - lambda_rest) / lambda_rest,    v_rad ~ c z_spectral   (for |v| << c)

after correction for the motion of the observer (barycentric) and, for M31, its systemic velocity. Relativistic, gravitational and cosmological shifts are added in their own frames where they matter. Line widths add thermal, turbulent and instrumental broadening; blends of lines are fitted, not ignored.

A radial velocity is not a distance. Within a local galaxy the Hubble law gives no depth. A spectral cube is **PPV** (position, position, velocity); the state lives in **PPP** (three spatial coordinates). Two scenes with the same PPV and different PPP cannot be told apart by any model of the cube alone; the first question of the programme (Q-0002) measures that limit at toy scale.

Observables that may break the degeneracy, each only where it is measurable: extinction and absorption (matter in front of a source), line ratios (conditions of excitation), photometry of resolved populations, polarisation, Zeeman splitting and Faraday rotation (projections and integrals of the magnetic field only), and priors from geometry and dynamics. Adding observables can reduce degeneracies; it does not guarantee their removal.

## 3. The candidate models

| Model | What it adds | Baseline it must beat |
| --- | --- | --- |
| M0 | Doppler only: velocities per line of sight, no 3D | none; it is the floor |
| M1 | kinematics of the disc: rotation curve, tilted rings | 3D-Barolo (S-0002) and FAT (S-0019), independent of this code (D-0007); published HI kinematics (S-0006, S-0007) |
| M2 | probabilistic assignment of depth with a prior on the geometry (thickness of the disc: S-0015) | M1 |
| M3 | extinction and absorption along the line of sight | M2; the reddened-fraction method of S-0015 where both apply (D-0007) |
| M4 | several bands and chemistry: line ratios, populations | M3 |
| M5 | hierarchical spatial inference over neighbouring regions | M4 |
| M6 | the light cone, and propagation to a common epoch | M5; optional, not in the main chain (D-0009, C-0027) |
| M7 | physical evolution of the state (standard physics; later BABE) | M6 |
| M8 | adaptive selection among the models above, at a fixed error contract | the best single model, at equal cost |

Each model serves the aim (HYPOTHESIS.md, D-0005): it is judged by what it lets the programme recover or rule out, not by whether it confirms a line of inquiry. Each row is an ablation of the next: a model enters only with the comparison against the row above on the same frozen data, with its cost. A model that does not beat its baseline is kept as a negative result.

## 4. Frames and time

**Frames.** Positions in ICRS on the sky; Galactic coordinates for the Milky Way; a disc frame of M31 (centre, position angle, inclination) whose parameters are sourced (T-0005; until then C-0002). Velocities name their frame: barycentric, heliocentric, LSR, Galactocentric or M31 systemic. A conversion between frames is a function with a test, never an implicit offset.

**Time.** Four times are kept apart and never mixed:

| Time | Meaning |
| --- | --- |
| observation epoch | when the light was recorded |
| emission epoch | when it left the region: t_em = t_obs - D/c in the local approximation |
| common epoch | a chosen time to which regions are propagated, in a stated frame, with a stated horizon |
| age | the age of a population, from its stellar evolution |

Across the M31 disc the emission epochs span about 127 thousand years (C-0004); across one SOL-500 sphere at most 1000 years (analysis/results/geometry.csv). Reconstruction is done on the observed light cone first; propagation to a common epoch comes after, with its horizon and uncertainty. A state later than the one observed is a prediction of a model, not an observation; bringing M31 to our epoch would need about 2.5 million years of evolution, whose stochastic detail is not identifiable.

**Alternatives.** Models of time or cosmology other than the standard ones (for example HRCM in time-matters) enter only as competing models with a test that tells them apart (C-0001).

## 5. What a model reports

For every reconstructed feature: the posterior or ensemble, its credible intervals at 50, 90 and 95 percent, the prior it would have without data, and a flag of identifiability (the posterior differs from the prior by more than a threshold fixed before the run). For every run: the data and their versions, the model and its version, the seed, the cost (time, memory, energy where measured), on the machine described in NATIVE.md.
