# GERG

**GERG** is the Galactic Environment Reconstruction Gauge: it measures how much of the state of matter in a galaxy can be reconstructed from observations (see HYPOTHESIS.md).

This is a research compendium. What the project knows is held in records, one file each: claims with their evidence and status, open questions with what would close them, decisions, sources with how far each was read, and outstanding work. Evidence is append-only; a claim changes status and is never reworded to earn one; a wrong claim stays, marked as refuted. Every statement below the title is either a fixed description of this form or computed from those records.

## What the project proposes

<!-- statement -->

The full formulation, with what is assumed and what would refute it, is in [`HYPOTHESIS.md`](HYPOTHESIS.md).

## Findings so far

The work is narrowed to one question (D-0014): how deep the HI gas of M31 lies relative to its stars, from the Doppler shift and from the extinction of resolved stars. Unpublished and not peer reviewed; every line names the claim that holds the number; the two-page account for an outside reader is [`docs/SUMMARY.md`](docs/SUMMARY.md).

| Finding | Claim |
| --- | --- |
| On a synthetic inclined disc the posteriors of the offset of the gas layer from the stellar midplane are calibrated (90 percent intervals cover the truth in 0.80 to 0.95 of the draws) | [C-0051](claims/C-0051.md) |
| The extinction of 700 stars narrows the offset to 32 to 58 pc everywhere; the Doppler shift alone only between azimuths of 30 and 75 degrees; both together are at most 5 percent narrower than the stars alone | [C-0052](claims/C-0052.md) |
| The velocity checks that the dust lies with the gas: with the dust 0.15 kpc off, the stellar posterior fails (coverage 0.36) and the velocity one does not (0.89) | [C-0053](claims/C-0053.md) |
| The reddened fraction of PHAT brick 15 follows the thick-disc model of PHAT XX within 0.12 in 36 cells with enough reddening | [C-0050](claims/C-0050.md) |
| Where PHAT has dust, the Doppler leverage is weak: at only 6 of 23 bricks the velocity narrows the offset below 0.7 of the prior | [C-0054](claims/C-0054.md) |
| On the real HI (LGLBS) a thin disc fits outside the footprint with a model error of 13.8 km/s; in 45 cells the velocity narrows the offset to 0.887 and 0.770 of the prior against 0.31 to 0.33 for the stars, and agrees with them in 45 of 45 | [C-0061](claims/C-0061.md), [C-0062](claims/C-0062.md) |
| With tilted rings (10.9 km/s) the velocity disagrees with the stars in 6 of 45 cells, 5 in one patch: the agreement is model-dependent | [C-0063](claims/C-0063.md), [C-0064](claims/C-0064.md) |
| In the cube the patch carries the Galactic foreground line at -2 km/s, and all 9 cells of brick 14 carry a second M31 component 40 to 50 km/s below the disc peak | [C-0067](claims/C-0067.md) |
| After decomposing the lines, the result in brick 14 depends on which line is taken as the disc (9 of 9 consistent with one rule, 0 of 9 with the other): the velocity can neither confirm nor refute the offset there | [C-0068](claims/C-0068.md), [C-0069](claims/C-0069.md) |
| A study of the dust-star offset in one SMC field exists, with its degeneracy with the stellar depth; a NASA ADS search by title found nothing for M31 or another inclined disc: novelty is not established | [C-0060](claims/C-0060.md), [C-0065](claims/C-0065.md) |
| The synthetic tables regenerate byte for byte on a clean clone and on four CI runners | [C-0057](claims/C-0057.md), [C-0058](claims/C-0058.md) |

The data are the public PHAT v2 catalogues and the public LGLBS HI v1.0 release (cite Koch et al. 2025; see [`docs/DATA.md`](docs/DATA.md)); the scripts and the frozen manifests are listed in [`analysis/README.md`](analysis/README.md).

## State

<!-- state -->

## What is happening now

<!-- now -->

## What has been overturned

<!-- overturned -->

## What stands

<!-- standing -->

## What is open, and who has to move it

<!-- open -->

## Recent versions

<!-- versions -->

## What to read

| File | What it is |
| --- | --- |
| [`HYPOTHESIS.md`](HYPOTHESIS.md) | the current formulation |
| [`build/BRIEF.md`](build/BRIEF.md) | the whole state on one page, leading with what was overturned. Start here to review or to resume |
| [`build/paper.md`](build/paper.md) | the paper, assembled from `manuscript/` and the records |
| [`claims/`](claims/README.md) | every claim with its type, status and evidence |
| [`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md) | where the thinking forks, and what would close each fork |
| [`TODO.md`](TODO.md) | outstanding work |
| [`VERSIONS.md`](VERSIONS.md) | every released version, with its iteration and decision |
| [`CHANGELOG.md`](CHANGELOG.md) | what changed by version, and which way each change cut |
| [`journal/`](journal/README.md) | the course of the work, one file per day, with what each session left open |
| [`docs/`](docs/README.md) | the design: architecture, models, validation, SOL-R, data, native compute, other repositories, roadmap |

## Reproducing the numbers

Each number is produced by a command listed in the [analysis guide](analysis/README.md). `python research.py context ID` prints one record and what it rests on; `python research.py check ID` runs the tests a claim names as its evidence.

```sh
python init.py              # once per clone: installs the commit gate and validates
python build.py --check     # before a commit
python build.py --test      # before a version
```

Nothing needs installing: the framework runs on the Python standard library. Anyone, human or agent, who changes anything here reads [`AGENTS.md`](AGENTS.md) first. The reasons for the rules are in [`docs/FRAMEWORK.md`](docs/FRAMEWORK.md).

## Citing and licence

[`CITATION.cff`](CITATION.cff). Cite the tag you read, not the branch. Text and code are under open licences; both texts are in [`LICENSES/`](LICENSES/).
