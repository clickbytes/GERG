# The author's other repositories

**Status: current (D-0003).** What ANDROMEDA expects of each of the author's repositories, what it offers each, and when each may become a submodule. Identifiers of their records are written qualified, `MATTER:C-0028`; an unqualified identifier here is a record of ANDROMEDA.

## 1. Policy (D-0003, in short)

1. Each repository is developed independently, by its own rules.
2. ANDROMEDA first offers **test cases**: a fixture, an independent oracle, a tolerance fixed before the run, a negative control; as an issue, which the repository may take or not. The same case lives here under `tests/upstream/<repository>/`.
3. A repository becomes a **submodule** under `modules/<name>` in the commit that first imports its code, with an integration test, pinned to a commit. The pin moves only after the tests pass.
4. A claim of another repository is never restated here as a fact of this programme.

The flow of work, when a gap is found: ANDROMEDA experiment, gap identified, issue upstream, branch and test there, merge by that repository's rules, integration test here, pin moved, release with the evidence.

## 2. Audit of 2026-12-06

Read with `gh` and clones on 2026-12-06 (journal/2026-12-06.md). Nothing was built except where stated; no result of these repositories was verified.

| Repository | Commit read | Version | Commits, first commit | Packaged | Last CI | Fact that matters here |
| --- | --- | --- | --- | --- | --- | --- |
| MATTER | 5bb21c0 | 0.21.0 | 95, 2026-12-06 | no | success | runs on the NOVA core, which holds 32 entities (`REL_ENTITY_LIMIT 32u`); its own records say numbers fit at "classroom size"; tests: 92 run, 66 skipped on Windows (need Linux x86-64 and gcc) |
| NOVA | 5e6eeb9 | 0.2.0 | 9, 2026-12-05 | no | success | the REL core; its pilot (NOVA:Q-0010) has three fixed domain families and is blocked by NOVA:Q-0009 |
| NOVA-X | c82b8f3 | none tagged | 26, 2026-12-06 | no | success | carries another snapshot of the REL VM (bed7ee6 of NOVA's research branch, not 5e6eeb9); states "Independent performance superiority: Not demonstrated" |
| BABE | 10c230a | 0.7.0 | 70, 2026-12-06 | no (an `engine` package in the tree) | success | a reference engine in pure Python: kick-drift-kick, Newtonian and tree gravity, isothermal and adiabatic SPH, conservation ledger, plugin contract; tests pass on this machine; also carries the author's cosmological variants |
| NICEIL | 7c674a7 | 0.3.0 | 205, 2026-12-05 | no | success | nuclear configurations; its hypothesis is not yet written (NICEIL:Q-0001) |
| time-matters | 7dbacb5 | 0.10.66 | 198, 2026-12-01 | yes (`hrcm`) | success | HRCM, a programme on the time of matter; modules on clocks, dilation, spectroscopy |
| origins-of-organization | a7fe312 | — | 139, 2026-12-03 | no | failure | compartments, adsorption, reaction networks |
| fate-of-carbon | 8a0af3e | — | 57, 2026-12-03 | no | success | the road of carbon from single-carbon compounds with evidence levels |
| recurrent-abiogenesis | 577cc28 | — | 532, 2026-11-30 | no | success | recurrent origin of life on Earth |
| lifeform-wannabies | ffcbfc5 | — | 96, 2026-12-01 | no | success | paused on 2026-12-03; **no licence** |
| SENSILICA | 6bfeb01 | — | 101, 2026-12-06 | no | success | sensory computing architectures for audio, vision, touch |
| research-boilerplate | 46b32b1 | 0.1.0 | 15, 2026-12-03 | no | release: failure | the template of this repository |

**Licences.** Every repository above except lifeform-wannabies carries `LICENSES/MIT.txt` (code) and `LICENSES/CC-BY-4.0.txt` (text). GitHub reports "no licence" because it does not read a `LICENSES/` folder; a `license` field in `pyproject.toml` (as time-matters has) or a top-level `LICENSE` would make it visible.

**Names that do not resolve** on 2026-12-06: clickbytes/ANDROMEDA, clickbytes/PARSEC, clickbytes/GENESIS. GENESIS is most likely the predecessor of BABE: BABE:T-0002 imports "the historical GENESIS source" of versions 1.0 to 1.7 (to confirm, T-0009). clickbytes/GERG exists, is empty and has no description (T-0002).

**Outside GitHub.** `D:/Git/local-bubble-ledger`, not a git repository, holds a supernova ledger for Sco-Cen and the Local Bubble (T-0010).

## 3. Role, test cases, and when

| Repository | What ANDROMEDA offers it | What ANDROMEDA may take from it | Submodule expected |
| --- | --- | --- | --- |
| **MATTER** | the reduction PPP to PPV as a lossy reduction with a witness; Doppler-shifted H-alpha (its line 2-3, MATTER:C-0044) with frames that must not be added without a transformation; a record of a SOL-R feature vector with unknown, absent, inapplicable and contradictory values | the semantics of the status of a value (DATA.md), as a contract cited at a commit | when a stage imports its code; possibly never for runtime |
| **BABE** | Sedov-Taylor blast (its open question BABE:Q-0003 needs a shock that carries momentum); a rotating disc in a fixed potential with an analytic rotation curve; a snapshot contract checked against PPV moments; a shared null model for the correlation dimension (BABE:C-0005, BABE:Q-0006), which MCI needs too | an independent generator of evolved scenes for the Synthetic Observer; later the evolution step of M7 | A05 to A08, importing `engine/` only, never its cosmological claims |
| **NOVA-X** | the linear part of the observation operator as a CSR kernel (its URF0 has a CSR family); extinction along a line of sight as additive propagation over a DAG (its X05); PSF convolution as a stencil (its X06); rows for its frozen benchmark (X10) with strong baselines | a measured gain, if one appears at a fixed error contract | A11 at the earliest |
| **time-matters** | a negative control: emission epochs t_em = t_obs - D/c across an inclined disc must be identical to the standard result, since HRCM itself states that causal structure cannot be assigned to matter; a positive case: gravitational plus transverse Doppler shift of a star in the M31 disc against weak-field relativity | a competing model of time, in an experimental profile only (C-0001) | after A07, if at all |
| **research-boilerplate** | the journal and its check (D-0004); the qualified identifiers of other repositories and the check that passes them by (D-0003); a note that its release CI fails | the template; its updates, merged by hand with a record | never: it is a template |
| **NOVA** | nothing directly: its pilot families are fixed; cases reach it through MATTER | nothing directly | never directly; only through MATTER |
| **NICEIL** | nothing now: its hypothesis is not written, and outside cases would steer it | nothing before chemistry enters (after A09) | after A09, if line H5 is taken up |
| **fate-of-carbon** | at most a source record: CO in molecular clouds of M31 as a single-carbon compound where nothing lives | nothing before A09 | after A09, if line H5 is taken up |
| **origins-of-organization**, **recurrent-abiogenesis** | nothing: laboratory and terrestrial scales, no contact | nothing before A09 | after A09, if line H5 is taken up |
| **SENSILICA** | nothing: spectral cubes would change its declared workloads | nothing | no |
| **lifeform-wannabies** | nothing: paused, and without a licence | nothing | no |

The first two cases are drafted by T-0006; whether they are opened as issues is the author's choice (T-0007).

## 4. One process, one NOVA

MATTER pins NOVA as `vendor/NOVA` at 5e6eeb9; NOVA-X carries another snapshot (bed7ee6). If both ever enter ANDROMEDA, they must not be loaded into one process, and NOVA is never added a third time.
