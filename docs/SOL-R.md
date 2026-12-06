# SOL-R: the template of an environment

**Status: proposal.** The neighbourhood of the Sun of radius R, used as an empirical template of a population and structure of matter, not as the ideal or only environment for life. SOL-500 is R = 500 ly (153.3 pc; analysis/results/geometry.csv). Radius, position, epoch and the definition of an environment are parameters (D-0002).

## 1. Radii and the two Suns

Radii to test, as far as the resolution allows: 10, 50, 100, 250, 500, 1000, 2000, 5000 ly. At the small end, M31 data may not carry enough information; the multi-scale comparison tests whether a similarity found at one radius holds at others.

Two templates are kept apart:

- **SOL-R now**: the present neighbourhood of the Sun, measured.
- **SOL-R at birth**: a model of the environment in which the Sun formed, with its uncertainty. Radial migration and the evolution of the Galaxy make the two different.

In M31 the counterpart of a SOL-R sphere is a projection of unknown depth (81 arcsec across for SOL-500 at the working distance, C-0003), not a sphere.

## 2. Layers

Each layer carries values, uncertainties and masks, and a status per value (DATA.md):

| Layer | Examples of features |
| --- | --- |
| stars | density, mass function, ages, metallicities, binarity where measurable |
| history | star formation history, traces of supernovae |
| gas | HI, H2 (through CO), ionised gas, hot plasma, temperature, phases |
| dust | column, 3D distribution where available (S-0001), clouds |
| fields | magnetic field (only its measurable projections), UV and X-ray radiation |
| kinematics | velocity dispersion, streaming, turbulence |
| structure | spatial organisation on several scales |
| chemistry | abundances and ratios (C/O, Mg/Si, Fe/Si) where data allow |

The abundance of gas is not the composition of stars or planets, and is never used as one. The Local Bubble is a separate template of geometry and of the history of feedback (S-0018, not read); it is not a condition for life. A local study of the supernova chain of Sco-Cen and the Local Bubble exists outside this repository (T-0010).

## 3. The working indices

Three families of measures, each a proposal, reported apart:

| Index | Asks | Candidate methods |
| --- | --- | --- |
| **MCI**, Matter Complexity Index | how differentiated and organised are the phases of matter, across scales | multi-scale correlation, mixture of phases, against a null model with the same density profile |
| **SSI**, Solar Similarity Index | how close are the features and their distributions to SOL-R | Mahalanobis distance on feature vectors, Wasserstein distance on distributions, posterior predictive checks |
| **ESI**, Environmental Stability Index | how long have the conditions held, and how often were they disturbed | history of star formation and supernovae, time between disturbances |

Rules:

1. Complexity is not mass, density, metallicity or entropy. MCI must be shown not to reduce to any of them.
2. Each index is normalised for resolution and selection before any comparison between galaxies.
3. A missing measurement is not a zero: it widens the uncertainty of the index or excludes the feature, and the coverage of each index is reported beside it.
4. A combined score, for example P = w1 MCI + w2 SSI + w3 ESI, is only an explicit scenario of weights, reported with a sensitivity analysis; it is never the headline.
5. Similarity to the Sun is not habitability. No index here measures the probability of life (line of inquiry H5, HYPOTHESIS.md).

## 4. Regions of M31

The candidate regions of M31 and their coverage by data are in [M31.md](M31.md).

## 5. The first vector (iteration 0.7)

From Gaia DR3, by `analysis/q0005/vector.py`, for the Sun's sphere of 500 ly and a holdout sphere (C-0033 to C-0035). Four of the eight layers are filled; the table is analysis/results/q0005.csv.

| Layer | Status | Value in the Sun's sphere |
| --- | --- | --- |
| stars | measured | 0.0144 stars per pc3 with M_G below 8 (a lower limit); luminosity function in 1 mag bins |
| kinematics | measured | heliocentric dispersions 36.2, 26.8, 19.1 km/s (bright subset) |
| dust | inferred | median A_G 0.071 mag (GSP-Phot, model dependent) |
| chemistry | inferred | median [M/H] -0.096 dex (GSP-Phot, model dependent) |
| history, gas, fields, structure | unknown | none fetched (T-0019) |
