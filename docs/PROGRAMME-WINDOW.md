# The Galactic Fingerprint programme (the Window is its instrument)

**Status: adopted as the overarching aim by D-0015 (2026-12-07).** Each branch still needs its literature search and go or no-go before any iteration builds on it. Written after a conversation in which the author asked for A to D to be planned together, with the data widened if needed, as a tool or a method, and then for the whole to be set against what astronomy, astrobiology and cosmology know and lack.

## The fingerprint

The **fingerprint of a region** of a galaxy is a vector of measurable features: the surface density and phase of the gas (atomic and molecular), the metallicity, the ages of the stars, the dust and its extinction law, the kinematics (rotation and dispersion), the rate of star formation and the radiation field, and the position in the disc (radius and height). The reference is the fingerprint of the neighbourhood of the Sun (the SOL-500 template of D-0002 and C-0003). Two regions are **alike** when their fingerprints are close by a stated distance.

The central question: **does the similarity of two fingerprints survive the observation?** A region of M31 may be truly like our own and look unlike it because the disc is tilted, the dust is in front, or the resolution blends the lines. The Window measures how often that happens and where the ranking of regions breaks.

The reason to compare is the search for conditions for chemical organisation (H5 of HYPOTHESIS.md): which regions of other galaxies resemble our own. **This is a comparison of environments. No result is evidence of life, and none is claimed (D-0016).** The idea of a galactic habitable zone is the nearest literature and is contested; it was not reached by the queries of I-0028 and is the task T-0032.

## Title

*Through a distorted window: does the similarity of regions survive the observation, and what carries over to nearer objects?*

## The idea in one paragraph

We see the Milky Way from inside and Andromeda from outside, tilted by about 77 degrees; discs of planets we can resolve, but only near; most else not at all. Every view distorts the state in its own way. The programme builds **one instrument** that takes a model with a known truth, passes it through a chain of named distortions, runs an inference and measures **how much of the truth survives**. Used on M31 it asks whether regions that are truly alike look alike. Used on discs it tests the same chain where the truth is known and the physics differs. Used on spectra it gives limits of detectability.

## The tool (methodology first, code later)

1. **Truth model** (generator): a state on a grid with named features; one per scale (galaxy, cloud or cluster, disc).
2. **Distortion operators**: inclination and projection, dust extinction, point-spread and line-spread, blending of lines, distance error. Each has a forward form, and for the linear ones an adjoint with the dot-product test.
3. **Solver**: kept separate from the generator (no inverse crime).
4. **Survival measure**: posterior width over prior width of a feature, and the rank correlation of recovered against true similarity, each with an interval.
5. **Frozen manifests**, predictions before results, claims with evidence: the existing framework of GERG.

The M31 depth work (D-0014, C-0050 to C-0070) is the first worked instance: extinction and Doppler are two operators of one state.

## The four branches

| Branch | Question | Role | Added data |
| --- | --- | --- | --- |
| A | Q-0029: does similarity of regions survive | the main result | Herschel dust; a PHANGS galaxy at several inclinations; Gaia and 3-D dust maps for the Milky Way |
| B | Q-0030: distortions on one scale | the method | none; the library and its tests |
| C | Q-0031: discs as the proving ground | validation where the truth is known | ALMA discs, a dust-disc transfer code |
| D | Q-0032: limits of detectability | the boundary | published spectra with and without haze |

## The tracks E to I: cross-checks in cosmology and astrobiology

Written from the memory of the agent, not checked against the literature (iteration 0.28 checks it). A track is a place where the same chain, a known truth through named distortions and a measure of survival, may be shown.

| Track | Question | Distortion | Where astronomy has a gap | Risk |
| --- | --- | --- | --- | --- |
| E, Q-0033 | cosmic shear | lensing, point-spread, blending | calibration of the shear, effect of baryons | crowded field; a cross-check of method only |
| F, Q-0034 | foreground separation (microwave background, 21 cm) | dust, synchrotron | dust against signal, a degeneracy like ours | crowded; a cross-check only |
| G, Q-0035 | the distance ladder | crowding, extinction | systematics of the calibrators, the Hubble tension | the most contested field |
| H, Q-0036 | Earth as a pixel | reduction to one point, phase, inclination | what survives of a known state | idea studied; novelty only in the common scale |
| I, Q-0037 | exoplanet transmission spectra | haze, cloud, stellar contamination | degeneracy of haze and composition; disputed detections | benchmark for D |

## What the literature says (I-0028, C-0071)

Abstracts of 35 ADS queries, ten works each (I-0028, T-0032). A: partly covered, since the galactic habitable zone has been applied to M31 by chemical evolution models (Spitoni et al. 2014, C-0072); the survival of such a comparison under observational distortion is not found. B: none found, only per-domain tools. C and D: partly. E to I: covered. Each field has its own tool for its own distortion; a common scale was not found, which is the gap of branch B and possibly a gap of no use. Go for B, then A (on the observational part) and C; go with caution for D; E to I only as cross-checks.

## The instrument so far

`src/gerg/window/` holds five named linear operators (blur, blend, extinction, line of sight, distance error) with their adjoints and the dot-product test, and the survival width and error and the rank correlation (I-0029, C-0075, C-0076). Inclination and a two-dimensional point-spread operator are the first additions, needed by branch A.

## First answer of branch A

On a synthetic galaxy (I-0030, C-0077) the ranking of regions by similarity to a reference breaks first under uncorrected dust on one feature, next under a beam of the size of a region at 77 degrees, and not under inclination alone for an observer that knows the angle. It is a synthetic result and not M31.

## Order

1. **B first, as a core** (operators, survival measure), re-running the existing M31 depth result through it as the first test of generality.
2. **A on M31**, then on a galaxy seen at several inclinations: a natural experiment.
3. **C**, with the cleanest truth.
4. **D last**, as a limit, never as a search for life.

Each branch opens with a literature search and a go or no-go. Novelty is `unknown` for all of them, and the project says so (FINDINGS.md).

## Boundaries

- No claim of life, of biosignatures found, or of a search for them. Branch D is a limit of detection.
- Planetary systems are not resolved in M31: only stellar populations and the medium, from parsecs to hundreds of parsecs.
- Nothing is sent or published by an agent (C1 and C2 of the old plan remain the author's).
- Data go to D:, since C: is nearly full.

## What it needs

- A decision of the author on the scope (this proposal) and on whether negative results are a product.
- An outside reader for the question of A early (the C1 of the old plan), because a ranking of distortions may already exist.
- The licences of the added data checked before use.
