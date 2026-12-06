# Architecture

How the repository is laid out, what each layer of the software does, and where each kind of file goes. The research framework (records, validator, generated views, versions) comes from research-boilerplate at commit 46b32b1 and is explained in [FRAMEWORK.md](FRAMEWORK.md); this document adds what ANDROMEDA puts on top of it.

## 1. The repository

```text
ANDROMEDA/
  README.md  TODO.md  OPEN_QUESTIONS.md  VERSIONS.md     generated from the records; never edited by hand
  HYPOTHESIS.md                                          the aim of the programme and its lines of inquiry (D-0005)
  AGENTS.md  CLAUDE.md                                   how to work here; read before any change
  CHANGELOG.md  CITATION.cff  IDS.txt  references.bib
  claims/ questions/ decisions/ tasks/ sources/ iterations/   the records, one file each
  journal/                                               the course of the work, one file per day (D-0004)
  docs/                                                  design documents (this folder)
    origin/                                              the founding documents, verbatim
  analysis/                                              scripts that produce every quoted number
    <question-id>/                                       a frozen manifest and the scripts of one question
    explore/                                             exploratory scripts; no claim rests on them (D-0006)
    results/                                             tables written by scripts, checked by tests
  simulations/                                           generators of synthetic scenes and observations
  src/andromeda/                                         the Python package (from stage A01)
  native/                                                the native compute framework (from stage A05; NATIVE.md)
  modules/                                               submodules, only under D-0003; empty until then
  tests/                                                 framework tests, domain tests, oracles, negative controls
    upstream/<repository>/                               test cases offered to other repositories (D-0003)
  data/                                                  small committed inputs; inputs.tsv lists the rest
  external/                                              fetched large inputs; ignored by git
  manuscript/  proofs/  reviews/  templates/  tools/  build/
```

### Where a file goes

| A file that ... | goes in | because |
| --- | --- | --- |
| states something the project knows | a record (`claims/`, ...) | the README, the brief and the paper are generated from records |
| says what was done in a session, in order | `journal/YYYY-MM-DD.md` | D-0004 |
| fixes a prediction before a result | the iteration record, section *Prediction* | the framework's rule; the record is committed before the run |
| freezes the inputs and cases of a run | `analysis/<question-id>/manifest.json` | as MATTER does; the manifest is committed before the run |
| computes a number that a record quotes | `analysis/*.py`, with a row in `analysis/README.md` | every number has one script |
| is a reusable piece of the pipeline | `src/andromeda/` | analyses import it; it is tested on its own |
| is a hot kernel | `native/` | NATIVE.md |
| is a case for another repository | `tests/upstream/<repository>/` | D-0003 |
| describes a design | `docs/` | this folder |
| records an exploratory look | the journal and `analysis/explore/` | D-0006 |
| records a literature search | `sources/searches/YYYY-MM-DD-<topic>.md` | docs/LITERATURE.md |

### Against the structure proposed in the founding documents

The specification (docs/origin/, section 10) proposed `experiments/`, `results/` and `adapters/` as top-level folders. They are folded into what the framework already has: preregistration is the iteration record, a frozen configuration is an analysis manifest, results are written by scripts under `analysis/results/`, and an adapter to another repository lives beside the code that uses it, in `src/andromeda/adapters/`, once there is such code.

## 2. The layers of the software

```text
  experiments, iterations          python: analysis/<question-id>/*.py, one command per number
        |
  pipeline                          python: src/andromeda/
        |   spectral      line profiles, calibration, Doppler and frames
        |   observer      the forward operator H: projection, light cone, PSF/LSF, masks, noise, selection
        |   tomography    PPV -> ensemble of PPP; the models M1, M2
        |   timeline      emission epoch, common epoch, horizon of prediction (M6)
        |   amrm          inference and model selection over M0..M8
        |   solr          the SOL-R template and its feature vectors
        |   complexity    MCI, SSI, ESI
        |   atlas         maps, export, queries
        |
  oracles                           python + numpy: independent reference implementations, slow and plain
        |
  native kernels                    C17 (+ NASM, CUDA): native/, behind a C ABI (NATIVE.md)
```

Rules that hold across layers:

1. **The oracle is the authority.** A faster implementation counts only where it agrees with the oracle within a tolerance fixed before the comparison. Where they disagree, the oracle is right until the disagreement is explained. (BABE keeps the same rule for its GPU engine, BABE:D-0003.)
2. **The generator of test scenes is not the operator of the solver.** Scenes for validation are made by code that shares no implementation with the `observer` used in fitting (VALIDATION.md, inverse crime).
3. **Every operator has its adjoint.** A linear part of H comes with H^T and passes the dot-product test, so that gradient-based inference and the native backends can be checked the same way.
4. **Absent is not zero.** Every value carries a status (measured, inferred, simulated, unknown, not applicable, absent, contradictory) and a mask; a computation never fills a missing value without saying so (DATA.md).
5. **Frames and units are explicit.** A position or a velocity names its frame; a time names whether it is an emission epoch, an observation epoch, a common epoch or an age (MODELS.md).

## 3. How the data flow

```text
 Milky Way data (Gaia, dust 3D, gas)      M31 data (PHAT/PHAST, HI, CO, dust, UV, spectra)
          |                                            |
          v                                            |
   SOL-R reference + uncertainty                       |
          |                                            |
          v                                            v
   Synthetic Observer: place SOL-R at M31  --->  same observation operator H
          |                                            |
          v                                            v
   reconstruction M0..M8 (no access to truth)   reconstruction M0..M8
          |                                            |
          v                                            v
   metrics against truth: error, coverage,      similarity map with errors and
   calibration, identifiability limits          explicit non-identifiability
          \___________________ only after ______________/
```

The right-hand column starts only after the left-hand column has shown, on frozen tests, what can be recovered (ROADMAP.md, stage A10).

## 4. Dependencies

- **Framework:** the Python standard library, as research-boilerplate requires; `python build.py --check` and `--test` install nothing.
- **Pipeline (from A01):** numpy, scipy and astropy, pinned with `uv lock` and installed with `uv sync --locked`. Spectral cubes as FITS with WCS; tables as Parquet or HDF5; large arrays as Zarr where chunking matters. Further packages enter with the analysis that needs them, never ahead of it.
- **External baselines:** 3D-Barolo (S-0002) as a separate program, its version recorded with every run.
- **Native (from A05):** a C17 compiler, NASM, CUDA; see NATIVE.md. The pipeline must run without them.
- **The author's repositories:** by URL and commit until D-0003 makes one a submodule.
