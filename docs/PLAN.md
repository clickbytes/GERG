# Plan of iterations

**Status: proposal.** The order in which the questions are to be taken, one iteration each, with the steps of each and the work that has to happen between them. The first iteration exists as a record (I-0001, planned); every later one is opened when its turn comes, with `python tools/release.py --open 0.Y --question Q-NNNN`, and its prediction is written then, not here. What this document says about a prediction is a sketch of what will have to be fixed, not the fixed prediction.

The order can change. A change of order is a line in the journal and an edit here naming the reason; a change of an iteration's question is recorded in the question.

## Progress

Counted by iterations released locally (merge commits on `main`, nothing pushed, no tag; T-0002), updated at each release.

| Iteration | State | Records |
| --- | --- | --- |
| 0.1 | released locally | I-0001, C-0005 to C-0008 |
| 0.2 | released locally | I-0002, D-0007, C-0009, C-0010 |
| 0.3 | released locally | I-0003, D-0008, C-0011 to C-0016 |
| 0.4 | released locally | I-0004, C-0017 to C-0023 |
| 0.5 | released locally | I-0005, D-0009, D-0010, C-0024 to C-0027 |
| 0.6 | released locally | I-0006, C-0028 to C-0032 |
| 0.7 | released locally | I-0007, C-0033 to C-0035 |
| 0.8 | released locally | I-0008, D-0011, C-0036 to C-0042 |
| 0.9 | released locally | I-0009, D-0012, C-0043 |
| 0.10 | released | I-0010, C-0044, C-0045: first brick of PHAT against the frame |
| 0.11 | released | I-0011, C-0046: the deficit repeats in two bricks |
| 0.12 | released | I-0012, D-0014, C-0047 to C-0049: the literature gate, go; the aim narrowed |
| 0.13 | released | I-0013, C-0050: f_red of PHAT XX reproduced in brick 15, weakly |
| 0.14 | released | I-0014, C-0051 to C-0053: H1 on a synthetic disc, calibrated; the Doppler shift checks the coupling |
| 0.15 | released | I-0015, C-0054: where the velocity has leverage among the bricks; the cube not reached |
| 0.16 | released | I-0016, C-0055: f_red in brick 14, not testable by the rule |
| 0.17 | released | I-0017, C-0056: the velocity leverage survives a fitted amplitude and coherent motion |
| 0.18 | released | I-0018, C-0057: reproduction from a clean clone; the two-page summary |
| 0.19 | released | I-0019, C-0058: byte equality of the synthetic tables on the four CI runners |
| 0.20 | released | I-0020, C-0059: full reading of the precedents; the SMC offset study found |
| 0.21 | released | I-0021, C-0060: the SMC offset study read; stellar-only part anticipated |
| 0.22 | released | I-0022, C-0061, C-0062: the real HI of M31 in the footprint; the velocity checks, adds little |
| 0.23 | released | I-0023, C-0063, C-0064: tilted rings; the agreement is model-dependent; a patch disagrees |
| 0.24 | released | I-0024, C-0065: the ADS search for precedents; nothing found by title |
| 0.25 | released | I-0025, C-0066, C-0067: line profiles; foreground in the patch, a second component in brick 14 |
| 0.26 | released | I-0026, C-0068, C-0069: decomposition; the result in brick 14 depends on which line is the disc |
| 0.28 | released | I-0028, C-0071, D-0015: the overarching aim and the literature of the nine branches; go for B |
| 0.27 | released | I-0027, C-0070: the abstracts of the nearest citing works; nothing placing the gas; an M31 3-D announcement |

## 1. Overview

| Iteration | Question | Stage (ROADMAP.md) | Kind | Needs before it |
| --- | --- | --- | --- | --- |
| 0.1 (released locally) | Q-0002: the limit of PPV on depth, at toy scale | A01, A02 | computation | T-0002, T-0012 |
| 0.2 | Q-0003: what existing methods already do | supports A03 | reading | — |
| 0.3 | Q-0007: depth from rotation and thickness in an inclined disc | A03 | computation | T-0005 (in part), T-0014 |
| 0.4 | Q-0008: depth from the extinction of resolved stars | A04 | computation | — |
| 0.5 | Q-0006: does the light cone matter; and consolidation | A07 (early), review | analysis, proofs | — |
| 0.6 | Q-0004: which M31 data cover which regions | prepares A05, A10 | data audit | T-0013 |
| 0.7 | Q-0005: SOL-500 as a feature vector from Milky Way data | A05 | data | data access |
| 0.8 | Q-0009: what the Synthetic Observer recovers of SOL-500 at M31 | A05, A06 | computation | 0.6, 0.7; native work if the profile asks |
| 0.9 and after | consolidation; posterior calibration (M5); evolution (M7); indices; the M31 pilot; native benchmark | A06 to A11 | — | section 4 |

Why this order:

- **0.1 first** because every later claim about depth rests on knowing where PPV stops, and it needs no external data. It also builds the machinery every later iteration uses: the operator with its adjoint, the separate generator, the reporting of identifiability.
- **0.2 before more models**, so that the models of 0.3 and 0.4 are measured against what already exists and not reinvented; it also sets the novelty of the claims of 0.1.
- **0.3 and 0.4** add the two physical sources of depth information one at a time, kinematics then extinction, as an ablation.
- **0.5** is the consolidation the framework asks for about every third iteration, and takes Q-0006, which is cheap and may remove a whole stage (A07).
- **0.6 and 0.7** fetch real data only once the methods exist to use them, and 0.6 comes first because the instrument models of 0.8 depend on it.
- **0.8** is the first measured limit of the aim on a realistic case.

## 2. Steps common to every iteration

1. **Before.** The tasks listed as needed are done. An exploratory session (D-0006) may come first to see whether the method runs at all; it produces questions, not results.
2. **Open.** From `main`, released: `python tools/release.py --open 0.Y --question Q-NNNN`. (The first iteration is opened by hand on `version/0.1`, since `main` has no released version yet.)
3. **Fix the prediction.** Each outcome and what it would mean; the threshold; the baseline; the negative control; the seeds and eligibility. The manifest `analysis/<question-id>/manifest.json`. Commit both, alone.
4. **Work.** Generator in `simulations/`, separate from the solver; operator and models in `src/gerg/`; run script in `analysis/<question-id>/`; tables in `analysis/results/` regenerated by a test. Every number gets a row in `analysis/README.md`.
5. **Close.** *Result*, *Decision*, *What it opens*; claims recorded; the question's status set; the changelog entry with its direction; *What remains* in HYPOTHESIS.md updated; the iteration closed with its date.
6. **Release.** `python tools/release.py --close`; a pull request from `version/0.Y` to `main`; the author merges it with a merge commit.
7. **Report** to the author: what was decided, what it changes in the aim or its lines of inquiry, what it opens, and the next question with its reason.

## 3. The iterations

### 0.1: the limit of PPV on depth, at toy scale (Q-0002, I-0001)

- **Before:** T-0002 (the address, then the first commit); T-0012 (numpy, a package); the author confirms the question (T-0001).
- **Steps:**
  1. Create `version/0.1`; set I-0001 running; commit the prediction already written in I-0001 and its manifest.
  2. Write the toy generator `simulations/toy_los/` from the manifest.
  3. Write the operator H and its adjoint in `src/gerg/observer/`: emission along a line of sight, attenuation by screens, a Gaussian line, channels, noise. Dot-product test.
  4. Write M0, M2-toy and M3-toy in `src/gerg/tomography/`, with explicit priors.
  5. Run scenes A, B, C-front, C-back over 200 seeds; the negative control; write `analysis/results/q0002.csv`.
  6. Read which outcome of the prediction occurred; if outcome 3, run the scan of optical depth and signal to noise.
  7. Record the claims; close; release 0.1.0.
- **Produces:** computation claims on the separability of the scenes; the first pieces of `src/gerg`; the test harness every later iteration reuses.
- **Then:** T-0006 (the MATTER case from scenes A and B, and the BABE case), T-0007 (whether to open them).

### 0.2: what existing methods already do (Q-0003)

- **Before:** nothing; it can also run in parallel with the end of 0.1 as a `research/` branch.
- **Steps:**
  1. Open the iteration; fix the prediction: which methods are expected to already report depth from PPV (kinematic distances, S-0017; projection studies, S-0016; tilted rings, S-0002), and what would count as a gap.
  2. Run recorded searches (docs/LITERATURE.md) on NASA ADS and arXiv: kinematic tomography, PPV to PPP inversion, tilted-ring and 3D kinematic modelling, depth and identifiability in spectral cubes, synthetic observation of the solar neighbourhood at extragalactic distance.
  3. Raise the reading level of the key sources (S-0002, S-0015, S-0016, S-0017 at least) to abstract or extract.
  4. Write the table of methods: what each recovers, from which data, under which prior, and what it says it cannot.
  5. Set the novelty of the claims of 0.1; name the baselines for M1 and M2 in docs/MODELS.md by a decision.
- **Produces:** observation claims from what was read; recorded searches; novelty set honestly; the baselines decided.

### 0.3: depth from rotation and thickness in an inclined disc (Q-0007)

- **Before:** T-0014 (3D-Barolo installed and checked); T-0005 at least for inclination and thickness priors (S-0006, S-0007, S-0015).
- **Steps:**
  1. Open; fix the prediction: how narrow the depth posterior is expected to be against the thickness, by inclination and position (near the minor axis, where rotation projects least, versus the major axis); the threshold for "narrows".
  2. Generator of inclined, rotating discs of known thickness and velocity dispersion, in `simulations/disc/`.
  3. M1, a tilted-ring fit in `src/gerg/tomography/`; compare its rotation curve with 3D-Barolo on the same cubes.
  4. M2: depth posterior per voxel with the thickness prior.
  5. Negative controls: a face-on disc; a wrong inclination prior.
  6. Measure width, bias and coverage; record; close.
- **Produces:** the first map of where kinematics give depth in a disc and where they do not; a calibrated comparison with 3D-Barolo.

### 0.4: depth from the extinction of resolved stars (Q-0008)

- **Before:** the disc generator of 0.3; a first, simple model of a PHAT-like instrument (depth limit, photometric errors, crowding).
- **Steps:**
  1. Open; fix the prediction: for which dust columns and stellar densities the reddened fraction of stars locates the dust layer to better than the M2 posterior, and by what margin.
  2. Extend the generator: dust layers at known depths, stars drawn through the disc, observed in several bands.
  3. M3 (extinction of stars) and M4 (several bands), with masks for missing bands.
  4. Ablation on the same data: M2, M3, M4; cost of each.
  5. Negative control: a region without dust.
  6. Record; close.
- **Produces:** the gain of extinction over kinematics, with its cost; the first instrument model, refined in 0.6.

### 0.5: does the light cone matter; consolidation (Q-0006)

- **Before:** nothing new.
- **Steps:**
  1. Open; fix the prediction: for which observables used so far the spread of emission epochs over their region (C-0004, and 1000 yr across SOL-500) is small against their time of change, so that M6 is not needed for them.
  2. List the observables of 0.1 to 0.4 with their characteristic times from standard stellar and interstellar physics, each with a source.
  3. Decide M6: kept for the observables where the ratio is not small, dropped for the rest; stage A07 closes either way.
  4. Consolidation: write the proof that the projection to PPV is invariant under moving emission along the line of sight at fixed velocity with no attenuation, turning the checked claim of 0.1 into a derived one (`proofs/`); search the literature for every claim of `unknown` novelty.
  5. A self-review of the whole programme (reviews/), as the framework asks.
  6. Read the profiles of 0.1 to 0.4: is native work needed for 0.8? If yes, T-0003 and T-0004 have to be decided now, and T-0008 run.
- **Produces:** a decision on M6; the first derived claim; a review; a decision on native work.

### 0.6: which M31 data cover which regions (Q-0004)

- **Before:** T-0013 (PHAST, GALEX, spectroscopy found or declared missing); T-0005 done.
- **Steps:**
  1. Open; fix the prediction: which candidate regions (docs/M31.md) are expected to have enough overlapping layers, and the rule for "comparable".
  2. Fetch the footprints and the headers of each release into `external/`, with rows in `data/inputs.tsv` and checksums; record licences.
  3. A script that computes the coverage table of docs/M31.md section 4, at each region's resolution.
  4. Write the instrument models used in 0.8 from the actual releases: PSF, LSF, depth, completeness, crowding.
  5. Record; close.
- **Produces:** the coverage map, written by a script; the list of comparable regions; instrument models from real releases.

### 0.7: SOL-500 as a feature vector (Q-0005)

- **Before:** access to Gaia DR3 and the dust map (S-0004, S-0001); queries recorded.
- **Steps:**
  1. Open; fix the prediction: which features of docs/SOL-R.md are expected to be computable from Milky Way data, and which only as unknown.
  2. Exploration first (D-0006) on the Gaia query and the dust cube, to see what they hold; then fixed queries, recorded with their text, date and row counts.
  3. A script that builds the vector for R = 500 ly with every value's status (docs/DATA.md), and for one holdout region of the Milky Way that 0.8 will not tune on.
  4. Record; close.
- **Produces:** the reference vector and a holdout vector, with statuses and masks.

### 0.8: what the Synthetic Observer recovers of SOL-500 at M31 (Q-0009)

- **Before:** 0.6 and 0.7 closed; native work in place if 0.5 decided it was needed.
- **Steps:**
  1. Open; fix the prediction: for each feature of the vector, recovered with calibrated intervals, recovered with bias, or not identifiable; thresholds of coverage and bias; the holdout used once.
  2. Place SOL-500 in an inclined disc at the working distance; observe it through the instrument models of 0.6, over several inclinations and noise realisations.
  3. Reconstruct with M0 to M4 (and M6 where 0.5 kept it), without access to the truth.
  4. Compare, feature by feature; negative controls of docs/VALIDATION.md section 5; then the holdout, once.
  5. Record the limits as claims; close.
- **Produces:** the first measured limit of the aim on a realistic case: which features of an environment like ours can be read from M31, and which cannot.

## 4. After 0.8, in outline

Each becomes an iteration with its own question when its turn comes; the questions are not recorded yet.

| Iteration | Content | Stage |
| --- | --- | --- |
| 0.9 | consolidation and review; decide what 0.8 changes in the lines of inquiry | — |
| 0.10 | M5: hierarchical posterior over neighbouring regions; calibration at nominal coverage | A06 |
| 0.11 | M7: evolution of a reconstructed state through BABE or standard physics; first submodule under D-0003 if BABE's engine is imported | A08 |
| 0.12 | MCI, SSI, ESI on several scales; stability of rankings | A09 |
| 0.13 | the pilot on real M31 data for the comparable regions of 0.6 | A10 |
| 0.14 | M8, the native benchmark against the roofline, reproduction end to end from a clean clone | A11 |

## 5. Work between iterations

Tasks that no iteration owns, and the latest point at which each is needed.

| Task | What | Needed by | Whose |
| --- | --- | --- | --- |
| T-0002 | where the repository lives; the first commit | 0.1 | author |
| T-0001 | confirm the first question | 0.1 | author |
| T-0012 | pipeline environment (numpy, scipy, astropy, uv) | 0.1 | project |
| T-0006 | test cases for MATTER and BABE | after 0.1 | project |
| T-0007 | whether to open them as issues | after T-0006 | author |
| T-0014 | 3D-Barolo installed and checked | 0.3 | project |
| T-0005 | sourced M31 parameters | 0.3 (in part), 0.6 | project |
| T-0013 | PHAST, GALEX, spectroscopy | 0.6 | project |
| T-0008 | roofline of the workstation | 0.5, if native work is needed | project |
| T-0003, T-0004 | ABI and language of native code | 0.5, if native work is needed | author |
| T-0009, T-0010, T-0011 | GENESIS; the Local Bubble ledger; offers to research-boilerplate | any time | author |

## 6. What would change this plan

- 0.1 ends in outcome 2 (a defect): the defect is fixed in an erratum 0.1.Z before 0.2.
- 0.2 finds that the method of 0.3 or 0.4 is already established with calibrated results: that iteration becomes a reproduction against the published result, not a development.
- 0.3 or 0.4 finds no depth information at all at realistic parameters: 0.8 is planned on two-dimensional features only, and that limit is the result.
- 0.5 finds native work necessary earlier than 0.8: T-0003, T-0004 and T-0008 move ahead of 0.6.
- Three iterations close without narrowing any line of inquiry: the reversal condition of D-0005 applies.

## 7. The plan of 2026-12-07, after 0.9

The aim for the next stage: GERG gives other scientists a result they can check, cite and use: the limit of what can be reconstructed of the state of matter of M31, with the tool that finds it. Three main points, each with three parts of three steps. The order follows the dependencies: A first, B1 and C1 in parallel with it, B2 and B3 after A3, C2 and C3 once B has results.

**A. Turn the frame into a test on real data of M31** (iterations 0.10 and 0.11; Q-0011)
- A1. Data on disk (T-0018): check the free space (496 GB free on 2026-12-07; the PHAST catalogue is 9.2 GB compressed); fetch the PHAT and PHAST catalogues, the HI cubes and the dust maps into `external/` with SHA-256; recompute the coverage from the footprints and find NGC 206.
- A2. Measure the assumptions (T-0020): the completeness curve from the catalogues (artificial star tests); separate the three mismatches of I-0008 and the width of the dust prior; the dust density from S-0010 and the test of C-0023.
- A3. A pilot on one real region: choose it by C-0032 (for example the ring at 10 kpc, northeast); run the Synthetic Observer with the measured completeness and dust; record which features are readable as claims with evidence.

**B. Add a method science can cite** (0.12 and later)
- B1. Literature and baselines: read S-0015, S-0019 and arXiv 2606.14973 in full and repeat the searches with ADS (T-0015, T-0016); build 3D-Barolo and FAT (T-0014); compare on the same scenes and report the difference honestly, also when GERG does not win.
- B2. The missing features: kinematics; dust as a feature and the vector of SOL-R completed with the 3D dust map and gas (T-0019); the hierarchical posterior over neighbouring regions (M5) with calibration at nominal coverage.
- B3. Publication for review: a manuscript with the negative results and the first overconfident solver; reproduction of every result from a clean clone; a preprint with a DOI, which is the author's decision.

**C. Make the tool usable by others** (from now on, in parallel)
- C1. Reproducibility: CI and the release workflow pass (on 2026-12-06 the release workflow failed for want of numpy; fixed in 0.10); a guide from nothing to a result and a shorter regeneration of the tables (the tests take about 15 minutes); the whole process run on a machine that is not this one.
- C2. Reusable resources: publish the SOL-500 vector and the holdout sphere with queries and checksums, after the comparison with published local values (T-0019); make the Synthetic Observer a benchmark (scene, instrument, truth, identifiability metrics); the test cases for MATTER and BABE (T-0006).
- C3. External review: observers' comments integrated by the skill `integrate-review`; issues in related repositories if the author agrees (T-0007); assembly and GPU only if a profile asks (T-0008, D-0010).

Decisions that are the author's: T-0001, the preprint and its DOI, issues in other repositories, the expansion of the acronym (D-0013).

## 8. The plan of 2026-12-07, after the narrowing (D-0014)

The aim is the depth of the HI of M31 relative to its stars, from the Doppler shift and from the extinction of resolved stars. Three branches, from the top.

**A. Foundation: is it new, and does the code work on real data**

- A1 (0.12): literature with a gate; Q-0013; the result is go, extend or change (I-0012).
- A2 (0.12): D-0014, the narrowed aim.
- A3 (0.13): reproduce the reddened fraction of PHAT XX in brick 15 from the catalogue; gate: agreement with the published values within their uncertainty, before B2.

**B. The test of H1: the Doppler shift alone against the Doppler shift with extinction**

- B1 (0.14): a synthetic disc with known truth, generator and solver apart; the depth posterior from the cube alone and with extinction; the swap of layers as negative control; the width, the coverage and the regions where it is not identifiable.
- B2 (0.15): real data in the region of bricks 13 and 15: a cut of the LGLBS cube, a rotation model with 3D-Barolo as baseline (T-0014), the extinction of PHAT; the product is a map of which velocity component lies in front of or behind the stellar layer, with its uncertainty and the regions not identifiable.
- B3 (0.16): robustness: the gas-to-dust ratio, the extinction law, the rotation model, a region kept out, a PHAST brick on the other side for the symmetry.

**C. Value outside**

- C1: an outside astronomer reads a two-page summary (the author decides).
- C2 (0.17): a short paper, RNAAS or arXiv (endorsement), with the data and the code on Zenodo (the author decides).
- C3: reproduction from a clean clone in one command; the catalogue of HI components with their depth class as a resource.

| Version | Step | Gate |
| --- | --- | --- |
| 0.12 | A1 and A2 | go, extend or change; D-0014 |
| 0.13 | A3 | agreement with PHAT XX |
| 0.14 | B1 | the solver matches the truth on the synthetic disc |
| 0.15 | B2 | the first map of depth |
| 0.16 | B3 | the result survives the changed assumptions |
| 0.17 | C | ready to send; the sending is the author's |

The main scientific risk is that nearly all the gas lies in the midplane layer, so that extinction does not separate depth; the result is then a measured limit of identifiability, which the aim admits (D-0005) and which makes a smaller paper.

## 9. After D-0015 and D-0016: the Galactic Fingerprint

The steps below are drawn as a tree, with decision rules and the records of each node, in docs/NEXT-STEPS.md.

Written 2026-12-07. The plan of section 8 reached its last step that an agent can take (iterations 0.12 to 0.27); its two outside gates, the outside reader and the short publication, remain the author's. The programme goes on under D-0015 and D-0016 (docs/PROGRAMME-WINDOW.md).

| Version | Step | Gate |
| --- | --- | --- |
| 0.29 | B: the survival measure and the operators on one worked case; the depth of M31 re-run through it (Q-0030), done: I-0029, C-0075, C-0076 | the measure reproduces the widths of C-0062 (to within 0.0005) and ranks two distortions: met |
| 0.30 | the galactic habitable zone and environment similarity in the literature (T-0032, done: C-0072, A partly covered by Spitoni et al. 2014) | the full text of Spitoni et al. 2014 read, and a go for A on the observational part only |
| 0.31 (made as 0.30, because 0.30 was a task) | A on a synthetic galaxy: the rank correlation of true against recovered similarity of regions (Q-0029), done: I-0030, C-0077 | the point at which the ranking breaks, with an interval: met (77 degrees with a 3 kpc beam; every inclination with uncorrected dust) |
| 0.32 | A on M31 against the neighbourhood of the Sun, with the data in hand | a ranking of regions by similarity with its interval, or a stated limit |
| 0.33 | C: a simulated protoplanetary disc moved through the Window (Q-0031) | the survival per feature, and where the result stops carrying |
| 0.34 | D: the limit of detectability for the benchmark cases (Q-0032) | a limit, never a claim of life |

The outside reader (C1) should read the summary before 0.29: the first question to ask is whether a common scale of survival across distortions is already in use or has no use. If the answer is that it is of no use, branch B is dropped and the programme narrows to the cases that stand alone (D-0015, reversal condition). The tracks E to I stay cross-checks and take no iteration of their own unless a result calls for one.

