# Findings and what stands between them and the world

Hand-written, kept by the author and the agents. The numbers are in the claim records; this file says what is known, what is not, and what must happen before anything leaves the repository. The list of claims shown in the README is `docs/FINDINGS.txt`.

## Where the work stands

The work is narrowed to one question (D-0014): how deep the HI gas of M31 lies relative to its stars, from the Doppler shift and from the extinction of resolved stars. Iterations 0.12 to 0.27 are released (v0.27.0). Nothing has been sent to anyone and nothing has been published.

## What is known (claims, not opinions)

- Synthetic calibration, extinction against velocity, PHAT bricks, LGLBS real data and the line decomposition: see the list in `docs/FINDINGS.txt` (C-0050 to C-0054, C-0061 to C-0070).
- Extinction fixes the offset to about 100 pc. The velocity adds little. In PHAT brick 14 the verdict depends on which of two HI lines is the disc (C-0068, C-0069).

## What is not known

- **Novelty is `unknown`.** A precedent exists for the SMC (C-0060) and PHAT XX proposes the idea in one sentence; searches by title and the abstracts of five citing works found nothing for M31 (C-0065, C-0070). Not found is not absent: full texts were not read, and an AAS abstract of 2023 announces M31 3-D structure (T-0031).
- T-0031, first look: the only M31 work found with the author of the AAS abstract is Clayton et al. 2025 (UV extinction curves, dust grains), not gas depth. Still not found is not absent.
- Which line is the disc in brick 14 (T-0030).
- The licence of the LGLBS data (not stated in the material read).

## The instrument

The Window exists in a first version (I-0029): `src/gerg/window/`, five operators with the dot-product test and a survival measure that reproduces the widths of the M31 depth work (C-0075), with a first ranking of two distortions on one case (C-0076).

## First answer of branch A

On a synthetic galaxy the similarity ranking of regions breaks first under uncorrected dust, then under a large beam at high inclination, not under inclination alone (I-0030, C-0077). No real galaxy yet.

## The second HI line of brick 14

On a wider grid neither of the two lines near brick 14 follows the tilted-ring model as a disc line would (C-0078): the question which one is the disc remains open, and with it the agreement of the velocity with the stars in that brick (C-0069).

## The tree of next steps

[docs/NEXT-STEPS.md](docs/NEXT-STEPS.md) draws every next step as a tree, with the decision rules written before the results and the two author gates (C1, C2).

## Actions required to close the plan (docs/PLAN.md section 8)

Nothing is sent or published until the author decides. The agent prepares, the author acts.

| Action | Who | State |
| --- | --- | --- |
| C1: choose an outside astronomer and send them docs/SUMMARY.md with a question: is this already known? | author | open; a draft of the message exists outside the repository |
| C2: choose RNAAS or arXiv; cite Koch et al. 2025 and the LGLBS acknowledgement; check the licence | author | open; an outline exists outside the repository |
| T-0031: find the paper behind the AAS abstract of 2023 and read it | agent | open; best done before C1 |
| T-0030: identify the disc line of brick 14 from the cube | agent | open |
| T-0001 | author | open |

## Rules for agents

1. Never write that the idea is new. Write that novelty is `unknown`, until C1 or T-0031 changes it.
2. Never send, post or publish: C1 and C2 are the author's.
3. A result in this file is a pointer to a claim; a new result is made as a claim first (skill `record`).

## The overarching aim

The programme is called the Galactic Fingerprint (D-0016): the fingerprint of a region is compared with that of our own neighbourhood. The README draws the branches. The search for conditions for life is the motivation and never a result.

D-0015 (2026-12-07) sets the translation of what is seen above the single question of D-0014: [docs/PROGRAMME-WINDOW.md](docs/PROGRAMME-WINDOW.md), branches A to D (Q-0029 to Q-0032) and the cross-check tracks E to I (Q-0033 to Q-0037). The literature search of iteration 0.28 (C-0071, abstracts only) found A and B open, C and D partly covered and E to I covered; go for B first; the galactic habitable zone of M31 has been computed by models (Spitoni et al. 2014, C-0072), so only the observational part of A may be new. The full text of that paper was read (C-0073): no inclination, extinction or resolution enters it. The fingerprint of the Sun's neighbourhood has been intersected with what M31 gives: three feature groups are comparable today (C-0074). Novelty stays `unknown`. Branch D is a limit of detectability, never a search for life.
