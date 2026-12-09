# GERG: the Galactic Fingerprint

**GERG** (Galactic Environment Reconstruction Gauge) measures how much of the state of matter in a galaxy can be reconstructed from observations (see HYPOTHESIS.md). Its programme is the **Galactic Fingerprint**: describe a region of a galaxy by a set of measurable features, compare it with our own region of the Galaxy, and ask whether the similarity survives the way we observe it. The motivation is the search for conditions for chemical organisation; **no result here is evidence of life, and no claim of life is made.**

This is a research compendium. What the project knows is held in records, one file each: claims with their evidence and status, open questions with what would close them, decisions, sources with how far each was read, and outstanding work. Evidence is append-only; a claim changes status and is never reworded to earn one; a wrong claim stays, marked as refuted. Every statement below the title is either a fixed description of this form or computed from those records.

## The Galactic Fingerprint at a glance

Andromeda is seen whole but tilted, through dust and at a limited resolution; our own neighbourhood is seen from inside. Both views distort. The programme builds one instrument, the **Window**: a model with a known truth is passed through named distortions, an inference with a separate solver follows, and a measure says how much of the truth survives.

```mermaid
flowchart TD
    FP["Fingerprint of a region: gas, metals, stellar ages, dust, kinematics, radiation, position in the disc"]
    SUN["Our own region: the neighbourhood of the Sun"]
    FP --> CMP{{"Similarity of two fingerprints"}}
    SUN --> CMP
    WIN["The Window: inclination, dust, resolution, blending, distance error"]
    CMP --> Q["Does the similarity survive the observation?"]
    WIN --> Q
    FIRST["First worked instance: the depth of the HI gas of M31 against its stars"] --> B
    Q --> B["B: one scale of survival, the core"]
    B --> A["A: regions of M31 against the Sun"]
    B --> C["C: protoplanetary discs as a proving ground"]
    B --> D["D: limits of detectability, never a search for life"]
    B -.-> X["Cross-checks: cosmic shear, foregrounds, the distance ladder, Earth as a pixel, haze"]
    A --> OUT["A similarity with an interval, or a stated limit"]
    C --> OUT
    D --> OUT
```

The next steps, as a tree with the author's gates and the decision rules, are in [`docs/NEXT-STEPS.md`](docs/NEXT-STEPS.md). The definition of the fingerprint, the order of the work and the boundaries are in [`docs/PROGRAMME-WINDOW.md`](docs/PROGRAMME-WINDOW.md). The decisions behind it are in [`decisions/`](decisions/README.md).

## The branches

The state of each branch is taken from its question record; each opens with a literature search and a go or no-go.

<!-- branches -->

## What the project proposes

<!-- statement -->

The full formulation, with what is assumed and what would refute it, is in [`HYPOTHESIS.md`](HYPOTHESIS.md).

## Findings so far

The first worked instance, and the part with data, is one question: how deep the HI gas of the Andromeda galaxy lies relative to its stars, from the Doppler shift and from the extinction of resolved stars. Unpublished and not peer reviewed. The list below is the claims named in `docs/FINDINGS.txt`, each with the title of its record; the account for an outside reader is [`docs/SUMMARY.md`](docs/SUMMARY.md), the data are described in [`docs/DATA.md`](docs/DATA.md) and the scripts with their frozen manifests in [`analysis/README.md`](analysis/README.md).

<!-- findings -->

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
| [`FINDINGS.md`](FINDINGS.md) | what is known, what is not (novelty is unknown), and the actions that close the plan; read it first when resuming |
| [`docs/PROGRAMME-WINDOW.md`](docs/PROGRAMME-WINDOW.md) | the Galactic Fingerprint programme: the fingerprint, the Window, the branches, the order and the boundaries |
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

## Citing

[`CITATION.cff`](CITATION.cff). Cite the tag you read, not the branch.

## Licence

Public domain. Everything written for this project (text, data and code) is dedicated to the public domain under [CC0 1.0](LICENSE): no rights are claimed, and anyone may copy, change and use it for any purpose without asking. Third-party material keeps its own licence; it is listed in [`CREDITS.md`](CREDITS.md) and marked file by file in [`REUSE.toml`](REUSE.toml).

If you think I deserve a contribution, please put my name somewhere in credits list. That should warm my heart <3
