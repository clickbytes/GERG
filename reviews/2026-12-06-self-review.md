# Self-review, 2026-12-06

**From:** the project (an agent, Claude Opus 5.5), re-reading its own founding records and documents.
**Why:** the framework asks for a re-reading for errors, drift and overclaims before every change of the formulation. D-0005 changed the formulation without one; this review is that re-reading, done after the change and before the first commit. The lapse is recorded here rather than hidden.
**Scope:** every record (D-0001 to D-0006, Q-0001 to Q-0006, T-0001 to T-0013, C-0001 to C-0004, S-0001 to S-0018), HYPOTHESIS.md, the documents in docs/ except FRAMEWORK.md and origin/, the journal of 2026-12-06, AGENTS.md.

## Errors

| Where | What was wrong | Corrected |
| --- | --- | --- |
| docs/NATIVE.md | figures computed here from specifications (CPU FP64 throughput, memory bandwidth, the ridge point of the roofline, transfer times of a cube) were marked as vendor specifications | relabelled *est.* with how each was computed |
| claims/C-0004.md | the statement carried a second fact (the 1000 years across SOL-500) | removed before recording; the fact is in analysis/results/geometry.csv |
| tasks/T-0002 to T-0010 | titles emptied by a shell function that overwrote the file it read them from | restored from the list they were made with (journal, session 1) |

## Overclaims

| Where | What claimed too much | Corrected |
| --- | --- | --- |
| decisions/D-0003.md | "The author accepted ... that the repositories are developed independently": the author's words were a question about which repositories could be developed that way | the context now quotes the author's words and says how they were read |
| docs/NATIVE.md | that Windows 10 lacks support for Intel Thread Director, stated as fact | marked as Intel's documentation, not tested here |
| docs/GLOSSARY.md | the Local Bubble "made by past supernovae", stated as fact | "in the standard account" |

## Drift

- **From the founding documents.** Every departure found is listed with its decision in docs/origin/README.md: submodules (D-0003), the role of MATTER, the reference workstation, the folders, the formulation (D-0005), exploration (D-0006). No other departure was found.
- **Of the formulation.** D-0005 loosened the top to an aim; the rules that keep a measured limit apart from a hoped-for one (prediction fixed per iteration, negative controls, what would end each claim) were checked to be still stated in HYPOTHESIS.md, AGENTS.md, docs/VALIDATION.md and docs/WORKFLOW.md.

## Checked and found sound

- Every number in the documents traces to analysis/results/geometry.csv, to a record, or is marked as a working value or an estimate.
- Every source is at `not read`, and its *Limits* say it was found by a targeted lookup, not a recorded search.
- Facts about other repositories in docs/UPSTREAM.md match the clones read on 2026-12-06 (commits named there): commit counts, first dates, versions in pyproject.toml, licences, the test run of MATTER (92 run, 66 skipped) and of BABE (passing).
- No claim is marked `new`; no claim is compared with a source.

## Left for later reviews

- Nothing has been read yet, so no statement has been compared with a source. The first review after reading begins with C-0002 against S-0006, S-0007, S-0011 and S-0012 (T-0005).
