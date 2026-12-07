# Roadmap

**Status: proposal. Narrowed on 2026-12-07 (D-0014): the stages that serve the depth of the HI of M31 relative to its stars (A01 to A04, A06, A10, A11) are kept in order; A05 is as built; A07 to A09 are parked.** Twelve stages, each with a deliverable and a gate. Each stage weighs 1/12. Implementation and validation are counted apart: a stage is *implemented* when its code and tests exist, and *validated* when its gate passed on frozen data with its negative controls. A plan, a document or a test of another repository counts for neither. Stages say *what* must exist; the iterations that build them, one question each, are ordered in [PLAN.md](PLAN.md).

On 2026-12-06: **0/12 implemented, 0/12 validated**, counted by the rule above. Toy-scale pieces exist (the operator with its adjoint and the generators of I-0001, I-0003 and I-0004; models M0 to M4 in toy form; the proofs of C-0024 and C-0025), but none passes its gate: A00 has local commits and a CI file that has not run and no fixed address (T-0002); A03 lacks the comparison with 3D-Barolo and FAT (T-0014); A04 lacks several bands and masks of missing data; A07 is closed by decision (D-0009), not built, and counts as neither.

| Stage | Deliverable | Gate | Records |
| --- | --- | --- | --- |
| A00 | repository from the template; records; journal; licences; CI; reproducible manifest | `python build.py --check` and `--test` pass on CI; the address is fixed | T-0002, D-0002, D-0003, D-0004 |
| A01 | Doppler operator and calibration of units and frames | analytic oracle; a test where depth is degenerate | Q-0002 |
| A02 | a small synthetic PPV cube, forward model, known truth | generator independent of the solver; first iteration of Q-0002 closed | Q-0002, T-0006 |
| A03 | M1 and M2 against an independent tilted-ring baseline | errors and calibration measured against 3D-Barolo | Q-0003, S-0002 |
| A04 | several bands, masks of missing data; ablation of M3 and M4 | each model against the row above, with its cost | Q-0002 |
| A05 | SOL-R from Milky Way data; Synthetic Observer; holdout regions | first SOL-R vector with statuses; recovery measured on holdouts | Q-0005, S-0001, S-0004 |
| A06 | M5: posterior, calibration, propagation of uncertainty, negative controls | coverage at nominal rates on frozen tests | — |
| A07 | M6: light cone and common epoch | a test of where the correction does not help | Q-0006 |
| A08 | M7: evolution through BABE or standard physics | conservation of mass and energy within the declared model | docs/UPSTREAM.md |
| A09 | MCI, SSI, ESI on several scales | stability of rankings; independent validation | docs/SOL-R.md |
| A10 | pilot on real M31 data: footprint, atlas of candidates | explicit non-identifiability where it holds | Q-0004 |
| A11 | M8 and the native benchmark; reproduction end to end; public atlas with errors | reproduction from a clean clone; speed claims against the roofline | T-0008 |

## The first experiment

Two scenes in 3D with identical PPV, and a third whose extinction is measured independently. Measure what M0 to M3 actually separate. Negative control: a swap of layers invisible to the operator, after which no model may report confidence in depth. No full catalogue of M31, no atomic simulation of a galaxy: first show what information can be recovered (Q-0002).

## Risks

What could stop the programme or empty its results, each with the record or rule that watches it.

| Risk | What it would do | Watched by |
| --- | --- | --- |
| depth is not identifiable from the available data | 3D reconstruction reduces to priors | Q-0002; reported as a limit, which meets the aim (D-0005) |
| the M31 layers do not overlap at a useful resolution | no region is comparable with SOL-R | Q-0004, docs/M31.md section 4 |
| SOL-R features exist only for the Milky Way | the comparison has nothing to compare | Q-0005 |
| the method already exists | no contribution beyond reproduction | Q-0003, docs/LITERATURE.md |
| drift under a loose aim | iterations that narrow nothing | the reversal condition of D-0005 |
| exploration taken for evidence | patterns confirmed on the data that suggested them | D-0006 |
| inverse crime | validation that only tests the solver against itself | docs/VALIDATION.md section 2 |
| native work before it is needed | effort without a scientific result | docs/NATIVE.md: nothing native before A05 except T-0008 |
| other repositories change under the pins | integration breaks | D-0003: pins move only after tests pass |

