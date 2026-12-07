# Analysis guide

How a reader reproduces each number. Every calculation the records or the manuscript quote has a row here: the claim, the script, its inputs, the command and what a run verifies. For a new or revised calculation, update its row in the same change.

## Rules for a calculation

- **Every random computation takes an explicit seed**, written in the script and in the iteration's method.
- **A table is written by its script and never typed.** A test regenerates it and compares it with the saved file; where a second implementation can check the result, it checks the newly generated table, not the saved one.
- **A figure that displays data is generated from the data**, not drawn.
- **An input records where it came from**: its source, its version or access date, and a checksum. Inputs that are not committed are listed in [`data/inputs.tsv`](../data/inputs.tsv).
- **A number is quoted with its denominator, its unit and its date.** A number with a time in it names what the time was.
- **Examples and self-tests are labelled as such**, and a missing input is named, not worked around.

## Guide

One table row per calculation, with these columns: the claim, the script, its inputs, the command, and what a run verifies.

| Claim | Script | Inputs | Command | What a run verifies |
| --- | --- | --- | --- | --- |
| C-0003, C-0004 | [`geometry.py`](geometry.py) | the working values of C-0002 and the design parameters written in the script | `python analysis/geometry.py --write` | writes [`results/geometry.csv`](results/geometry.csv); `tests/test_geometry.py` regenerates it, compares it with the saved file and checks the two quoted values by a second construction |
| C-0005, C-0006, C-0007, C-0008 | [`q0002/run.py`](q0002/run.py) | [`q0002/manifest.json`](q0002/manifest.json), frozen before the run; the generator `simulations/toy_los/scenes.py` | `python analysis/q0002/run.py --write` | writes [`results/q0002.csv`](results/q0002.csv) and [`results/q0002_scan.csv`](results/q0002_scan.csv); `tests/test_q0002.py` regenerates both, checks the adjoint of the operator and the negative control. [`results/q0002_first_run.csv`](results/q0002_first_run.csv) is the failed first attempt, kept and not regenerated |
| C-0011 to C-0016 | [`q0007/run.py`](q0007/run.py) | [`q0007/manifest.json`](q0007/manifest.json), frozen before the run and amended by D-0008; the generator `simulations/toy_disc/disc_scenes.py` | `python analysis/q0007/run.py --write` | writes [`results/q0007.csv`](results/q0007.csv) and [`results/q0007_thickness.csv`](results/q0007_thickness.csv); `tests/test_q0007.py` regenerates both, checks the closed-form geometry against rotation matrices and the sensitivity against finite differences. [`results/q0007_first_run.csv`](results/q0007_first_run.csv) is the first attempt, kept |
| C-0017 to C-0022 | [`q0008/run.py`](q0008/run.py) | [`q0008/manifest.json`](q0008/manifest.json), frozen before the run; the generators `simulations/toy_stars/star_scenes.py` and `simulations/toy_disc/disc_scenes.py` | `python analysis/q0008/run.py --write` | writes [`results/q0008.csv`](results/q0008.csv) and [`results/q0008_derived.csv`](results/q0008_derived.csv); `tests/test_q0008.py` regenerates both and checks the mixture likelihood against a loop over stars |
| C-0027 (and the theorems C-0024, C-0025) | [`q0006/ratios.py`](q0006/ratios.py) | [`q0006/manifest.json`](q0006/manifest.json), frozen before the run | `python analysis/q0006/ratios.py --write` | writes [`results/q0006.csv`](results/q0006.csv); `tests/test_q0006.py` regenerates it, checks the bound on random functions and the invariance with the operator of I-0001; the proofs are `proofs/C-0024.md` and `proofs/C-0025.md` |
| C-0032, C-0031 | [`q0004/coverage.py`](q0004/coverage.py) | [`q0004/manifest.json`](q0004/manifest.json), frozen before the run and amended after the first (`after_first_run`) | `python analysis/q0004/coverage.py --write` | writes [`results/q0004.csv`](results/q0004.csv); `tests/test_q0004.py` regenerates it and checks the rule; [`results/q0004_first_run.csv`](results/q0004_first_run.csv) is the first attempt, kept; C-0031 is checked by `tests/test_geometry.py` |
| C-0033 to C-0035 | [`q0005/vector.py`](q0005/vector.py) | [`q0005/manifest.json`](q0005/manifest.json), frozen before the queries | `python analysis/q0005/vector.py --fetch` then `--write` | needs the network once; writes [`results/q0005.csv`](results/q0005.csv) and [`results/q0005_queries.csv`](results/q0005_queries.csv); `tests/test_q0005.py` regenerates the vector from the kept rows when they are on the machine |
| C-0036 to C-0042 | [`q0009/run.py`](q0009/run.py) | [`q0009/manifest.json`](q0009/manifest.json), frozen before any code, amended after the first run (`after_first_run`, D-0011) | `python analysis/q0009/run.py --write` (about 8 minutes), `--holdout` once | writes [`results/q0009.csv`](results/q0009.csv); first and second runs and the holdout kept beside it; the generator is `simulations/sol_at_m31/scene.py`, the solver `src/gerg/tomography/environment.py`; `tests/test_q0009.py` checks the saved tables against the claims and does not regenerate them |
| C-0044, C-0045 | [`q0011/compare.py`](q0011/compare.py) | [`q0011/manifest.json`](q0011/manifest.json), frozen before any file was fetched, amended once before the first count (brick choice) | `python analysis/q0011/fetch.py URL OUT` for the catalogue, then `python analysis/q0011/compare.py --write` | writes [`results/q0011.csv`](results/q0011.csv); the catalogue (1.5 GB) is in `external/` and not in git, its checksum in data/inputs.tsv; `tests/test_q0011.py` checks the saved table and, when the catalogue is on the machine, its checksum |
| C-0046 | [`q0012/grid.py`](q0012/grid.py) | [`q0012/manifest.json`](q0012/manifest.json), frozen before brick 13 was fetched | `python analysis/q0012/grid.py --write` (needs the two catalogues in `external/phat/`) | writes [`results/q0012.csv`](results/q0012.csv); `tests/test_q0012.py` checks the grid and the classification on synthetic input and the saved table |

## Simulations

A simulation lives in `simulations/<model>/` with a README that states the question it answers, its parameters, the command and the check. Report what the model shows and how sensitive that is to its parameters separately from empirical support: a simulation changes the status of no observation.
