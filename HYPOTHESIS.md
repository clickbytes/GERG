# GERG: the aim of the programme

**Version:** 0.28.0

**Status:** a research programme stated as an aim, not as a hypothesis (D-0005). Unpublished and not peer reviewed.

The file keeps the name HYPOTHESIS.md because the tools of the framework read it. It holds the current formulation and nothing else: no number that a record holds, no history. A change to the statement below is a decision with `formulation: changed`.

## Statement

GERG (Galactic Environment Reconstruction Gauge) asks how much of the spatial, chemical, dynamical and temporal state of matter in another galaxy can be recovered from the light that reaches us, and by which methods. It proposes no answer in advance. The first galaxy is M31; the first yardstick is the neighbourhood of the Sun of radius 500 light-years (SOL-500), with the radius as a parameter.

The programme follows five lines of inquiry. Each is a question, not a prediction; each may be taken up, narrowed or dropped without changing the aim.

- **H1.** Does combining kinematics, photometry, spectra and extinction recover more than the Doppler shift alone, and for which observables?
- **H2.** Can the statistical similarity of an M31 region to SOL-R be recovered through the selection function of real instruments, without resolving every star?
- **H3.** Does reconstructing on the observed light cone, then propagating to a common epoch, change anything that matters, and for which kinds of object?
- **H4.** Can choosing among models adaptively lower the cost of computation at the same error?
- **H5.** What, if anything, do the features of an environment say about conditions for chemical organisation? Never read as evidence of life.

**The Galactic Fingerprint (D-0016).** The programme describes a region of a galaxy by a set of measurable features, its fingerprint, compares it with that of our own neighbourhood, and asks whether the similarity survives the observation. The comparison is of environments; no result is evidence of life.

**Overarching aim (D-0015).** Above the focus below stands the translation of what is seen: for a model with a known truth, how much of its state survives the distortions of its observation, measured on one scale, with the depth of the HI of M31 as the first worked instance and with branches for similarity of regions, protoplanetary discs and limits of detectability (docs/PROGRAMME-WINDOW.md). Nothing in it is read as evidence of life.

**Current focus (D-0014).** The programme works on H1 for one question: how much of the depth of the HI gas of M31, relative to its stars, the Doppler shift gives alone and how much the extinction of resolved stars adds, region by region, with the regions where it is not identifiable named. H2 to H5 are parked until that has a result. **First result (I-0022, C-0062):** in the footprint of PHAT bricks 14 and 15 the extinction of stars gives the offset of the gas layer to about 100 pc, the Doppler shift of the real HI adds at most 4 percent and agrees with it in 45 of 45 cells, which is a weak check that the dust follows the gas. **Qualified (I-0023, C-0064):** with a tilted-ring model of the rotation the velocity disagrees with the stars in 6 of 45 cells, in one patch, either because of a gas-dust offset of about 0.15 kpc or because of non-circular motion; the agreement is model-dependent. **Line profiles (I-0025, C-0067):** the cells of that patch also carry the Galactic foreground line and brick 14 a second M31 component, so the velocity needs a decomposition before it can speak. **Decomposed (I-0026, C-0069):** in brick 14 the answer depends on which of two lines is taken as the disc, so the velocity can neither confirm nor refute the offset there; in the other 31 cells of brick 15 it agrees.

## When the aim is met

For the features and regions chosen, each carries either a reconstruction with a calibrated uncertainty or a stated limit beyond which these data cannot decide it. A negative answer meets the aim as fully as a positive one: "not recoverable from these data" is a result.

## Where the rigour is

Nothing is refuted at this level, because an aim to measure has no falsifier. The rigour sits one level down and is not loosened (D-0005):

- every iteration fixes, before its result, the prediction, the threshold, the baseline and the negative control;
- every claim carries what would end it;
- an absent value is not zero, synthetic data are labelled, and standard physics is the baseline (C-0001).

A line of inquiry becomes a hypothesis with a falsifier only when an iteration gives a reason to predict its outcome, by a later decision.

## What is assumed

- C-0001: standard physics is the baseline; alternatives enter only as competing models.
- C-0002: working M31 geometry (distance, inclination, systemic velocity), to be replaced by sourced values (T-0005).

## What is meant by the words

- **PPV / PPP.** Position-position-velocity (what a spectral cube measures) and position-position-position (three spatial coordinates). A PPV datum does not fix a PPP position.
- **SOL-R.** The neighbourhood of the Sun of radius R, as a template of an environment: populations, gas phases, dust, radiation, kinematics, structure, chemistry. SOL-500 is R = 500 ly. In M31 its counterpart is a projection of unknown depth, not a sphere.
- **Environment.** A region together with the features of SOL-R measured in it, each with uncertainty and mask. Not a single star, not a planet.
- **Identifiable.** A feature is identifiable from a dataset when distinct values of it give distinguishable data under the observation operator; otherwise any value reported for it comes from the prior.
- **Line of inquiry.** A question the programme follows (H1 to H5). The founding documents called them hypotheses; here they carry no prediction until a decision gives them one.
- **MCI, SSI, ESI.** Working names of three families of measures (complexity, similarity to SOL-R, stability of conditions), defined in docs/SOL-R.md. They are proposals, not physical quantities, and are reported apart.
- **Emission epoch / observation epoch / common epoch / age.** The time light left a region, the time it was recorded, a chosen time to which regions are propagated in a stated frame, and the age of a population. Never mixed.

## What remains

In the order of [docs/PLAN.md](docs/PLAN.md), one iteration each:

1. Q-0002: answered at toy scale by I-0001 (C-0005 to C-0008): PPV alone carries no depth, and a line ratio adds it relative to a known dust screen, asymmetrically. It is not yet answered for a disc: Q-0007 and Q-0008.
2. Q-0003: what existing methods already do, before any novelty is claimed.
3. Q-0007: answered at toy scale by I-0003 (C-0011 to C-0016): the height of a compact cloud narrows to 0.37 of its prior at 77 degrees, 0.78 at 45, not at 10; it depends on thickness times tan i against radius. Not yet for smooth gas, and not against 3D-Barolo or FAT.
4. Q-0008: answered at toy scale by I-0004 (C-0017 to C-0023): stars locate the dust at any inclination, beating rotation at 77 degrees from 100 stars; the stellar scale height sets a floor; dust tied to gas is an assumption (C-0023).
5. Q-0006: answered by I-0005 (C-0024 to C-0027, D-0009): the light cone is negligible for the slow observables, marginal for HII regions and young stars, excluded for supernova remnants across the disc.
6. Q-0004: answered at the level of documentation by I-0006 (C-0032): the rings at 5 and 10 kpc and between them are comparable on both sides, the ring at 15 kpc on the northeast side; files and footprints are T-0018.
7. Q-0005: answered by I-0007 (C-0035): four of eight layers of SOL-R from Gaia DR3; the rest is T-0019.
8. Q-0009 (answered at the level of the luminosity function by I-0008: C-0037 to C-0042; kinematics, chemistry and the other layers not tested, T-0020): what a Synthetic Observer recovers, feature by feature, of SOL-500 placed at the distance of M31.
