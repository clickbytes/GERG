# Next steps: the tree of the Galactic Fingerprint

**Status:** a plan, not a result. Written 2026-12-07 after I-0028 (C-0071) and T-0032 (C-0072). Each node names the record that carries it. Nothing here is sent or published; the two author gates are marked.

## The tree

```mermaid
flowchart TD
    R["Galactic Fingerprint (D-0016), Window (D-0015)"]
    R --> C1{{"AUTHOR: C1, outside reader: is a common scale of survival in use, or of no use?"}}
    C1 -->|"in use"| CUT["cite it; narrow to the observational part of A"]
    C1 -->|"of no use"| DROP["drop B; the programme narrows to A-observational and D (D-0015 reversal)"]
    C1 -->|"not known / open"| T1
    R --> T33["T-0033: full text of Spitoni et al. 2014"]
    T33 -->|"no observed distortion enters the model"| T1
    T33 -->|"distortion is accounted for"| CLOSE["A is covered; D-0015 reversal condition; A becomes a cross-check"]
    T1["0.29, Q-0030: survival measure and operators on the M31 depth case"]
    T1 -->|"reproduces C-0052 and C-0062 widths"| T2
    T1 -->|"does not reproduce"| FIX["fix the measure before anything else; the failure is a claim"]
    T2["0.31, Q-0029: A on a synthetic galaxy: rank of true against recovered similarity"]
    T2 -->|"ranking breaks at a stated inclination or dust level"| T3
    T2 -->|"ranking survives"| T3
    T3["0.32, Q-0029: A on M31 against the neighbourhood of the Sun"]
    T36["T-0036: fingerprint of the Sun's neighbourhood from Gaia"] --> T3
    T30["T-0030: disc line of PHAT brick 14"] --> T3
    T3 --> OUT1["a ranking of regions with an interval, or a stated limit"]
    T1 --> T4
    T4["0.33, Q-0031: C, simulated protoplanetary disc through the Window"]
    T34["T-0034: public ALMA discs, licences and checksums"] --> T4
    T4 --> OUT2["survival per feature; where it stops carrying to the galactic scale"]
    T1 --> T5
    T35["T-0035: published spectra with and without haze"] --> T5
    T5["0.34, Q-0032: D, limit of detectability for the benchmark cases"]
    T5 --> OUT3["a limit, never a claim of life"]
    R -.-> X["E to I (Q-0033 to Q-0037): cross-checks; no iteration of their own unless a result calls for one"]
    OUT1 --> C2{{"AUTHOR: C2, short publication (RNAAS or arXiv)"}}
    OUT2 --> C2
    OUT3 --> C2
```

## What the tree has done so far

- **T-0033, gate G0, passed on 2026-12-07 (C-0073):** the full text of Spitoni et al. 2014 shows no observational distortion in the habitable-zone calculation of M31, so A-observational stays open and the work goes on to 0.29.

- **T-0036 done on 2026-12-07 (C-0074):** only three groups of features are measurable on both sides today; the fingerprint for A is that intersection, and the Sun's gas and star-formation history are the first additions.

- **0.29 done on 2026-12-07 (I-0029, C-0075, C-0076):** gate G1 holds (the measure reproduces the 135 widths of C-0062 to within 0.0005); a first ranking of two distortions on one case; the tree goes on to 0.30.

- **T-0034 done for the pilot, T-0035 first look, on 2026-12-07 (S-0032, S-0033):** the DSHARP page (no licence stated, cite DSHARP I) and the exoALMA page (public, cite exoALMA I and II) were read; one DSHARP image is downloaded with its checksum; five benchmark cases are listed for branch D, their data and licences not yet checked.

- **0.30 done on 2026-12-07 (I-0030, C-0077):** on a synthetic galaxy the ranking of regions by similarity breaks first under uncorrected dust on a feature, then under a 3 kpc beam at 77 degrees, and not under inclination alone; one expectation of six was wrong (the beam breaks only at 77 degrees).

- **T-0030 done on 2026-12-07 (C-0078):** on a 7 by 7 grid of the cube around brick 14 neither HI component follows the tilted-ring model well enough to be called the disc line (the line near -95 km/s is everywhere and 33 km/s off; the line near -140 km/s is in half the apertures); the disc line stays open (T-0037).

## Nodes, in the order of the work

| Node | Owner | What it needs | Record | Gate to pass |
| --- | --- | --- | --- | --- |
| T-0033, full text of Spitoni 2014 | agent | journal access | T-0033 | reading_level fulltext written into the source |
| 0.29, survival measure on the M31 depth case | agent | the existing data of 0.14 to 0.16 | Q-0030 | reproduces the widths of C-0052 and C-0062 |
| 0.30, galactic habitable zone and environment | agent | nothing new | T-0032, C-0072 | done: A partly covered |
| T-0036, Sun's neighbourhood fingerprint | agent | Gaia, already in the repository | T-0036 | a table with uncertainties and a checksum |
| 0.31, A on a synthetic galaxy | agent | the measure of 0.29 | Q-0029 | the rank breaks at a stated level, with an interval |
| T-0030, disc line of brick 14 | agent | the LGLBS cube | T-0030 | the coherent structure is named or excluded |
| 0.32, A on M31 | agent | 0.31, T-0036, T-0030 | Q-0029 | a ranking with an interval, or a limit |
| T-0034, public discs | agent | access and licence | T-0034 | checksums in data/inputs.tsv |
| 0.33, C on discs | agent | 0.29, T-0034 | Q-0031 | survival per feature; where it stops |
| T-0035, benchmark spectra | agent | access to the papers and MAST | T-0035 | three cases with licence |
| 0.34, D on the benchmarks | agent | 0.29, T-0035 | Q-0032 | a limit, with the conditions for withdrawing a detection |
| C1, outside reader | author | the two-page summary of docs/SUMMARY.md | T-0001 | the author decides and sends |
| C2, publication | author | a venue and the licence of the data | T-0001 | the author decides and publishes |

## Decision rules (written before the results)

1. **After C1.** "In use": the claim is cited and A narrows to its observational part. "Of no use": B is dropped and the programme keeps A and D. "Open": the tree goes on unchanged.
2. **After T-0033.** If the full text shows an observed distortion entering the model, A is covered and D-0015's reversal condition applies. Otherwise A stays open in its observational part.
3. **After 0.29.** If the measure does not reproduce C-0052 and C-0062, no later iteration may use it; the failure becomes a claim.
4. **After 0.31.** A break in the ranking at a stated inclination or dust level is a result; no break is a result too. Neither is a claim about life.
5. **Cross-checks** E to I take an iteration only when a result of A, B, C or D needs the same method somewhere else.

## Boundaries

- No node is a search for life. D asks for a detectability limit; its benchmark cases are disputed by their authors.
- Each branch opens with its own go or no-go. The literature has been read in abstracts only for branches A to I (C-0071, C-0072); full texts are the first step of each branch that depends on a published claim.
- Novelty is `unknown` throughout (FINDINGS.md).
