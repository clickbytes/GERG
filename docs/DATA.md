# Data

**Status: proposal.** The contract every value in the pipeline follows, the formats, and the queue of datasets to audit. No catalogue has been fetched yet (Q-0004, Q-0005). Every source named below is recorded at `not read` (LITERATURE.md).

## 1. The record of a value

Every value that enters or leaves the pipeline carries:

| Field | Content |
| --- | --- |
| region | identifier of the region or cell |
| position | coordinates with their frame: ICRS, Galactic, or the M31 disc frame (MODELS.md) |
| epoch | which time it is (observation, emission, common epoch, age) and its value |
| scale | radius or resolution element |
| observable | what is measured, with its unit |
| value | a number, a distribution or samples |
| uncertainty | standard error, covariance, or interval with its level |
| mask | where the value is defined |
| status | one of the values below |
| provenance | dataset, release, instrument, query or script, and the checksum of the input |

### Status of a value

Seven values, adapted from the semantics of MATTER (MATTER:docs/SEMANTICS.md at commit 5bb21c0), which keeps unknown, absent, inapplicable and contradictory values apart in one structure:

| Status | Meaning | Example |
| --- | --- | --- |
| measured | read from an observation | a flux in a PHAT band |
| inferred | computed from measurements by a stated model | a depth from M2 |
| simulated | produced by a simulation or the Synthetic Observer | a synthetic cube |
| unknown | applicable, not measured | the metallicity of a region no spectrum covers |
| not applicable | the observable does not exist there | Zeeman splitting where there is no line |
| absent | measured to be absent, with its limit | no HII region above a flux limit |
| contradictory | two sources disagree beyond their errors | two catalogues of one star |

**Absent is not zero, and unknown is not absent.** No computation fills an unknown value without a distribution of its error and a status of `inferred` or `simulated`.

## 2. Formats

- Spectral cubes and images: FITS with WCS, as released.
- Tables: Parquet, or HDF5 where a release uses it; never CSV for catalogues.
- Large arrays produced here: Zarr, chunked to the access pattern.
- Every input that is not committed has a row in [data/inputs.tsv](../data/inputs.tsv) with its source, version or access date, size and SHA-256, and is fetched into `external/`, which git ignores. An analysis checks the checksum and stops when it differs.
- Small fixtures for tests are committed under `tests/` or `data/`.

## 3. The queue of datasets

To audit for each: release, footprint, PSF and LSF, depth and completeness, units, frame, licence, size.

| Layer | Dataset | Use | Source record |
| --- | --- | --- | --- |
| Milky Way stars | Gaia DR3 | SOL-R reference | S-0004 |
| Milky Way dust | 3D dust map of Edenhofer et al. 2024 | SOL-R reference, extinction | S-0001 |
| Milky Way structure | the Local Bubble | SOL-R history and geometry | S-0018 |
| M31 stars | PHAT (23 bricks, northeast, about 117 million stars, DOI 10.17909/T91S30); PHAST (13 bricks, south, over 90 million stars, DOI 10.17909/aa43-mt38, CC BY 4.0 stated on its page) | populations, ages, extinction | S-0003, S-0013, S-0014, S-0021 |
| M31 atomic gas | HI 21 cm cubes | kinematics, gas | S-0005, S-0006, S-0007 |
| M31 atomic gas, LGLBS v1.0 | strict first-moment, zeroth-moment and error maps (24 arcsec) from the VLA with GBT (the cube of 15.5 GB is not downloaded); served by ws-cadc.canfar.net/vault/files; the README asks for citation of Koch et al. 2025 and an acknowledgment | velocity centroid in a cell (I-0022) | S-0030, S-0028 |
| M31 molecular gas | CO (IRAM, CARMA) | molecular phase | S-0008 |
| M31 dust | HELGA (Herschel); dust models | dust column and temperature, extinction priors | S-0009, S-0010 |
| M31 radiation | GALEX UV, the whole of M31 | young populations, radiation field | S-0022 (summary only; archive route unconfirmed) |
| M31 spectra | spectroscopy of HII regions (85 regions in the sample of S-0023, 3.9 to 24.7 kpc) and of stars | chemistry, kinematics | S-0023 (summary only); stellar spectroscopy not found |

The optical lines [O III] and [O II] measure ionised oxygen in gas, not molecular oxygen of atmospheres; O2 and O3 of planets in M31 are not observable with this design.
