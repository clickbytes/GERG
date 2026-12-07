# Programme proposal: the Window (translation of what is seen)

**Status: proposal.** Not a decision; it changes the scope of D-0014 and needs the author's decision (a decision record with `formulation: changed`) before any iteration runs. Written 2026-12-07 after a conversation in which the author asked for A to D to be planned together, with the data widened if needed, as a tool or a method.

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
