# Changelog

What changed in what a reader is given, by version. Every entry says which way it cut for the hypothesis: `[for]`, `[against]` or `[neutral]`. A reader is told to weigh the authors' judgement by that ratio, and `python research.py stat` counts it. An entry says what was overturned, not only what was added.

Version numbers: `0.Y.Z`, where `Y` is the iteration and `Z` an erratum to it. Whether the formulation in HYPOTHESIS.md changed is not in the number: a decision record says so, and [VERSIONS.md](VERSIONS.md) shows it. `1.0.0` is reserved for the first formulation with explicit assumptions, its core claims derived, and at least one falsifiable prediction that was not put in by hand. Tooling and rules take no number. A version is in progress until this file has a section for it.

## Unreleased

- [neutral] The two HI lines near PHAT brick 14 were mapped on a 7 by 7 grid of the cube: neither follows the tilted-ring model as a disc line would (T-0030, C-0078); the prediction did not hold.
## 0.30.0 (2026-12-07)

- [neutral] Branch A has a first answer on a synthetic galaxy: where the ranking of regions by similarity to a reference breaks under inclination, beam and dust (I-0030, C-0077); a defect of Blur for kernels longer than the signal was fixed.
- [neutral] Public disc data for branch C were read (DSHARP release page and exoALMA data page; one DSHARP image with its checksum) and five benchmark cases for branch D were listed (T-0034, T-0035, S-0032, S-0033).
## 0.29.0 (2026-12-07)

- [neutral] The Window has a first version: five operators with adjoints and a survival measure that reproduces the 135 widths of the M31 depth work; a ranking of two distortions on one case (I-0029, C-0075, C-0076).
- [neutral] The Gaia vector of the Sun's neighbourhood was intersected with what PHAT and LGLBS give in M31: three feature groups are comparable now and 7.9 percent of the Sun's stars would be visible (T-0036, C-0074).
- [neutral] The full text of Spitoni et al. 2014 was read: its habitable-zone calculation for M31 has no observational distortion, so the observational part of branch A stays open (T-0033, C-0073, S-0031).
- [neutral] The galactic habitable zone of M31 has been computed by chemical evolution models (Spitoni et al. 2014); branch A is partly covered, its observational part open (T-0032, C-0072).
- [neutral] The programme is named the Galactic Fingerprint (D-0016): a region is described by a vector of features, compared with our own neighbourhood, and the question is whether the similarity survives the observation; the README gains a diagram and a table of the branches generated from the question records; no result is evidence of life.
## 0.28.0 (2026-12-07)

- [neutral] D-0015 sets the translation of what is seen above the question of D-0014; the literature of the nine branches was read in abstracts (I-0028, C-0071): the common scale of distortions (B) and the survival of similarity (A) were not found, the cross-checks in cosmology and astrobiology are covered.
## 0.27.0 (2026-12-07)

- [neutral] The abstracts of the five works nearest to the programme were read on NASA ADS: none places the HI gas in depth from extinction with velocities; an AAS abstract announces M31 and 3-D structure (I-0027, C-0070, T-0031).
## 0.26.0 (2026-12-07)

- [neutral] A two-Gaussian decomposition of the HI spectra of the footprint cells: with the component nearer to the model as the disc 43 of 45 cells agree with the stars, with the strongest component 34 of 45 and none of brick 14; which line is the disc there is open (I-0026, C-0068, C-0069).
## 0.25.0 (2026-12-07)

- [neutral] The LGLBS cube was read in the footprint cells: the patch where velocity and stars disagree carries the Galactic foreground line at -2 km/s, and all cells of brick 14 carry a second M31 component 40 to 50 km/s below the disc peak; a single-layer velocity model is poor there (I-0025, C-0066, C-0067).
## 0.24.0 (2026-12-07)

- [neutral] NASA ADS searched: no title among the citations of PHAT XX, Murray et al. and Yanchulova Merica-Jones et al. places the gas of an inclined disc in depth from extinction and velocity; shallow, by title (I-0024, C-0065).
## 0.23.0 (2026-12-07)

- [neutral] A tilted-ring model of the real HI of M31 (rings fitted outside the footprint) lowers the model error to 10.9 km/s and shows the velocity disagreeing with the stars in 6 of 45 cells in one patch of brick 15; the earlier agreement was model-dependent (I-0023, C-0063, C-0064).
## 0.22.0 (2026-12-07)

- [neutral] The real HI of M31 (LGLBS v1.0 strict first-moment map) was reached and used: model error 13.8 km/s measured outside the footprint; in 45 cells of PHAT bricks 14 and 15 the velocity narrows the offset to 0.887 and 0.770 of the prior, the stars to 0.31 to 0.33, and the two agree in 45 of 45 cells (I-0022, C-0061, C-0062, S-0030).
## 0.21.0 (2026-12-07)

- [neutral] The SMC study of the dust-star offset (Yanchulova Merica-Jones et al. 2021) read in part: it anticipates the stellar-only part of the programme, with its degeneracy with stellar depth, and uses no gas kinematics (I-0021, C-0060).
## 0.20.0 (2026-12-07)

- [neutral] Full reading of the tomography section of PHAT XX and the method of Murray et al.: the combination with HI data is proposed there as future work, and an SMC precedent for the offset from dust and stars is named; novelty narrowed (I-0020, C-0059, T-0027).
## 0.19.0 (2026-12-07)

- [neutral] The synthetic tables of the depth line regenerate byte for byte on the four CI runners (Ubuntu and Windows, Python 3.10 and 3.13, numpy 2.2.6 and 2.5.5); the CI now fails if a table changes (I-0019, C-0058).
## 0.18.0 (2026-12-07)

- [neutral] A clean clone of the branch regenerated the synthetic tables of the depth line byte for byte in 14 and 18 seconds with numpy only; a two-page summary for an outside reader was written, its numbers checked against the records (I-0018, C-0057, docs/SUMMARY.md). One machine only.
## 0.17.0 (2026-12-07)

- [neutral] The velocity leverage on the vertical offset of the gas in the synthetic disc survives a rotation amplitude fitted from the cells of a ring (widths 0.94 of those with a prior) and a coherent non-circular pattern of the same rms (coverage 0.915 against 0.897 for independent noise; the prediction expected lower); the combined posterior stays calibrated (I-0017, C-0056). A larger coherent amplitude, a warp and several HI components are not tested.
## 0.16.0 (2026-12-07)

- [neutral] The off-axis test of the reddened fraction could not be made as fixed: in PHAT brick 14 (far side, 13.5 kpc) only 9 of 93 cells have enough reddening (rule: 10); the 9 agree with the geometric model (I-0016, C-0055). Where the model has leverage PHAT has little dust, so the gate rests on the weak reproduction of brick 15.
## 0.15.0 (2026-12-07)

- [neutral] Where the Doppler shift has leverage among the 23 PHAT bricks: 6 of 23 are below 0.7 of the prior (the best 0.64), all on the far side; bricks 13 and 15, used so far, have 0.90 and 0.81. The LGLBS cube of M31 was not reached (503 and 404 from the data centre; the address is from a summary of a paper), which is recorded as a block of access (I-0015, C-0054, T-0018).
## 0.14.0 (2026-12-07)

- [neutral] H1 on a synthetic inclined disc (generator independent of the solver, 42 cells, calibrated): the extinction of 700 stars locates the vertical offset of the gas layer to 32 to 58 pc everywhere, the Doppler shift alone to 0.34 to 0.82 of a 0.3 kpc prior between azimuths of 30 and 75 degrees and not at all on the minor axis, and the two together are at most 5 percent narrower than the stars; the Doppler shift is a check of the dust-gas coupling (dust 0.15 kpc off the gas breaks the stellar posterior, coverage 0.36, not the velocity one). The velocity result is optimistic: the rotation curve and the non-circular motions are given to the solver (I-0014, C-0051 to C-0053).
## 0.13.0 (2026-12-07)

- [neutral] Gate A3 of the depth line passed in a weak form: a two-component fit of the colour of red giants in 147 cells of PHAT brick 15 gives a reddened fraction that follows the geometry of a thick disc at 77 degrees within 0.12 in the 36 cells with enough reddening; the brick lies on the major axis, where the model varies little, so the test has little leverage (I-0013, C-0050).
## 0.12.0 (2026-12-07)

- [neutral] The aim is narrowed to the depth of the HI of M31 relative to its stars, from the Doppler shift and from the extinction of resolved stars (D-0014, formulation changed). Five recorded searches and the partial reading of five works found the idea for the Small Magellanic Cloud (Murray et al. 2023) and no work for M31; the novelty stays unknown until the full reading and NASA ADS (I-0012, C-0047 to C-0049, T-0022). H2 to H5 are parked.
## 0.11.0 (2026-12-07)

- [neutral] The deficit of the frame against PHAT repeats: in pre-registered grids of nine apertures in bricks 15 and 13 the catalogued stars are 0.285 and 0.399 of the frame's (medians), 0.41 inside the footprint, so the frame overstates them by a factor of 2 to 3 at about 10 kpc on the northeast side (I-0011, C-0046). Two bricks of one side; population, dust and thickness are not separated.
## 0.10.0 (2026-12-07)

- [neutral] First contact of the frame with a real catalogue: in an aperture of 81 arcseconds at the centre of PHAT brick 15 (about 10.6 kpc deprojected) there are 0.465 of the stars the frame of the Synthetic Observer predicts (outcome 2 of the prediction, by 0.035), at every magnitude, so the deficit is population, dust or thickness and not completeness; the turnover of the counts is at F475W 27.0 to 27.5 (I-0010, C-0044, C-0045). The release workflow now installs numpy. One brick, one aperture; the limit of I-0008 is to be restated with measured quantities before it is quoted for M31.
- [neutral] The programme is renamed GERG, the Galactic Environment Reconstruction Gauge, at the repository clickbytes/GERG; the package is `gerg` (D-0013). Records of what was decided before keep the old name.
## 0.9.0 (2026-12-07)

- [neutral] Consolidation at 0.9: three of 19 typed numbers corrected against their tables (C-0043); six assumptions listed as untested against real data; the next iteration will test the dust density before the hierarchical posterior (D-0012). Nothing new is claimed about M31 (I-0009, reviews/2026-12-07-consolidation-0.9.md).
## 0.8.0 (2026-12-07)

- [neutral] First measured limit of the aim, at the level of the luminosity function of resolved stars: with the dust density known and the disc model right, the bright bins of SOL-500 (M_G below 2) are read to 0.04 to 0.15 dex from an aperture at M31; with the dust unknown to a factor 10 none is identifiable at 77 degrees; the faint bins are not identifiable; a scale height 23 percent off biases the answer by 0.1 dex at any inclination (I-0008, C-0036 to C-0042, D-0011). A first run with a solver exact about geometry and approximate about the instrument was sharp and wrong; it is kept. The holdout sphere repeats the pattern.
## 0.7.0 (2026-12-06)

- [neutral] The sphere of 500 light-years around the Sun is written as a vector from Gaia DR3 (217,965 stars with M_G below 8; density 0.0144 per cubic parsec; dispersions 36, 27 and 19 km/s), with four layers filled (two measured, two inferred) and four unknown, and a holdout sphere that resembles it within the thresholds fixed before (I-0007, C-0033 to C-0035). The first Gaia fetches were truncated at 50,000 rows and discarded. Nothing was compared with a published local value yet (T-0019).
## 0.6.0 (2026-12-06)

- [neutral] A literature-level audit of the layers of M31 against the 81 arcseconds of a SOL-500 region finds the rings at 5 and 10 kpc and the region between them comparable on both sides of the disc, the ring at 15 kpc only on the northeast, the centre with a caveat of crowding, and NGC 206 unknown (I-0006, C-0032); the sourced values of the distance, the inclination and the rotation of M31 bracket the working ones (C-0028 to C-0031). Nothing was downloaded; the prediction was inconsistent with its own manifest (the radial reach of PHAT), recorded in the iteration. Five sources are raised from `not read` to the abstract or extract level and three new ones recorded.
## 0.5.0 (2026-12-06)

- [neutral] The light cone does not matter for the slow observables of the models: across the disc of M31 the spread of emission epochs is below 0.5 percent of the characteristic time of old stars, dust, molecular clouds and the HI pattern, 1 to 3 percent for young massive stars and HII regions, and 250 percent for visible supernova remnants (I-0005, C-0027); model M6 leaves the main chain (D-0009) and the light-cone line of inquiry has an answer at this precision. The first two theorems are derived (C-0024, C-0025), native work is deferred past 0.8 on measured run times (D-0010), and a consolidation review found and corrected one transcription error (reviews/2026-12-06-consolidation-0.5.md).
## 0.4.0 (2026-12-06)

- [neutral] In a toy line of sight, the colours of resolved stars locate a dust sheet, and gas tied to it, to 0.26, 0.14, 0.084 and 0.047 of the prior thickness for 30, 100, 300 and 1000 stars, at any inclination; with 100 stars or more this beats rotation at 77 degrees, and an uncertain stellar scale height (10 percent) sets a floor of about 0.07 (I-0004, C-0017 to C-0023). The prediction's bound on the effect of the stellar height was overturned (1.8 to 1.9 against 1.5). Toy only; the dust-gas tie is an assumption (C-0023).
## 0.3.0 (2026-12-06)

- [neutral] In a toy inclined disc, rotation and a prior on thickness narrow the height of a compact cloud to 0.37 of the prior at 77 degrees, 0.78 at 45 and not at all at 10 degrees; the posterior is calibrated over all azimuths (I-0003, C-0011 to C-0016). Two points of the prediction were overturned: coverage cannot be demanded inside sectors of a latent azimuth (D-0008), and the narrowing does not vanish near the axes when thickness times tan i approaches the radius. Toy only; no comparison with 3D-Barolo or FAT.
## 0.2.0 (2026-12-06)

- [neutral] Existing methods for depth from velocity data were searched (five queries, a shallow tool) and read at abstract level at best: two 3D tilted-ring fitters, Monte Carlo kinematic distances, a published use of the reddened fraction of stars to measure the thickness of M31's disc, and kinetic tomography for the Milky Way (docs/METHODS.md). The prediction that extinction of resolved stars would be unclaimed was overturned in part: PHAT XX already uses it, to measure thickness (I-0002, C-0009, C-0010, D-0007). Nothing is marked `known` or `new` yet; the searches are to be repeated deeper (T-0016).
## 0.1.0 (2026-12-06)


- [neutral] ANDROMEDA starts from research-boilerplate at 46b32b1. Its scope, first target (M31) and first template (SOL-500) are fixed by the author, their numbers kept as parameters (D-0002); the founding documents are kept verbatim in docs/origin/.
- [neutral] The founding plan of eight submodules from the start is overturned: an audit found every candidate repository between 0 and 7 days old and none an importable package, so repositories receive test cases first and become submodules only with the first import of their code (D-0003).
- [neutral] MATTER's role is narrowed from "core of the data model" to the semantics of the status of a value: its runtime core holds 32 entities (docs/UPSTREAM.md).
- [neutral] A dated journal is kept beside the records, with a check that every thread a session leaves open is a task or a question (D-0004); identifiers of other repositories are written qualified, `MATTER:C-0028`, and the check of identifiers passes them by.
- [neutral] The programme is stated as an aim to measure, not as a hypothesis (D-0005, answering Q-0001): the five sub-hypotheses of the founding documents become lines of inquiry without falsifiers, and falsifiers are written per iteration. Two assumptions (C-0001, C-0002) and two computations of the working geometry (C-0003, C-0004) are recorded.
- [neutral] Exploration is allowed without preregistration; it makes questions, never claims, and what it finds is confirmed on data it was not found in (D-0006).
- [neutral] Fourteen sources are recorded for the layers of M31, its distance and geometry, the Local Bubble and the recovery of 3D structure from PPV data (S-0005 to S-0018), all at `not read`; PHAST, GALEX and spectroscopy are not yet found (T-0013).
- [neutral] A self-review before the first commit corrected three errors and three overclaims, among them estimates labelled as specifications in docs/NATIVE.md and an acceptance by the author stated more strongly than the author's words in D-0003 (reviews/2026-12-06-self-review.md).
- [neutral] The work is ordered in eight iterations with their steps (docs/PLAN.md); three questions fill the gaps between the toy limit and the central test (Q-0007, Q-0008, Q-0009), and the first iteration is planned with its prediction written before any code (I-0001).
- [neutral] At toy scale (one line of sight, eight cells, a known dust screen), PPV alone carries no depth and an H-alpha to H-beta ratio adds it only relative to the dust, and asymmetrically: gas in front of the screen is separated in 99.5 percent of 200 realisations, gas behind it in 25.5 percent at optical depth 1 and signal to noise 20 (I-0001, C-0005 to C-0008). The prediction expected both to separate; it was overturned for gas behind the screen. A toy cannot move a line of inquiry, hence neutral.
- [neutral] The reference workstation has 10 cores and 16 threads, not 16 cores as the founding document says, and no AVX-512 (docs/NATIVE.md).
- [neutral] The repository starts from the research boilerplate: records, one validator, generated views (D-0001). `main` is an index and each iteration is one branch `version/0.Y`; the README is compiled from the records and `VERSIONS.md` lists the released versions.
