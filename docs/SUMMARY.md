# GERG in two pages: the depth of the HI gas of M31 relative to its stars

**Status:** a summary for a reader outside the project, written from the claim records (each number carries its record). Unpublished, not peer reviewed. Sending it to anyone is the author's decision.

## The question

An HI cube of a galaxy gives position and line-of-sight velocity, not depth. For an inclined disc such as M31 (77 degrees) the rotation curve gives the position of the gas along the line of sight only through the change of radius, so the vertical offset of the gas layer from the stellar midplane is poorly constrained by the Doppler shift. The extinction of resolved stars gives it directly: the fraction of red giants behind the dust layer (Dalcanton et al. 2023, PHAT XX, measured for the stellar thickness) changes with the height of the dust. We ask, region by region: **how much of this offset does the Doppler shift give alone, how much the extinction of stars, where is each identifiable, and are the posteriors calibrated?** The programme (GERG) was widened at first to a template of the Sun's neighbourhood; it was narrowed to this question on 2026-12-07 (D-0014).

## What is known and what was not found

The idea of ordering HI velocity components by the extinction of stars exists for the Small Magellanic Cloud (Murray et al. 2023, C-0047). In five recorded searches and the partial reading of five works no work was found that does it for M31 or states where it is not identifiable (C-0048). This is an absence with a shallow tool (a general web search), the works were read in part, and NASA ADS was not queried: the novelty is not established (T-0022, T-0016).

**Precedent found in the full reading (I-0020, C-0059):** PHAT XX itself proposes the combination with HI data as future work in one sentence, and cites a study of the SMC (Yanchulova Merica-Jones et al. 2021) that inferred the line-of-sight depth and the gas-stellar midplane offset from dust and stars; that study was read in part (I-0021, C-0060): it measures the dust-star offset in one SMC field and shows its degeneracy with the stellar depth at fixed reddened fraction, without gas kinematics. The stellar-only part of this programme is therefore anticipated; what is not, as far as read, is a map across M31, the HI gas as the layer, the velocity as a check of the dust-gas coupling, and the calibrated limits of identifiability.

## What was done, with the numbers

**On a synthetic inclined disc** (generator and solver share no code; truths drawn from the priors; 42 cells, radius 4 to 14 kpc, azimuth 0 to 90 degrees): the 90 percent intervals cover the truth in 0.80 to 0.95 of the draws for each of the velocity alone, the stars alone and both (C-0051). The extinction of 700 stars narrows the offset of the gas layer to 0.107 to 0.192 of a 0.3 kpc prior in every cell (32 to 58 pc); the Doppler shift alone narrows it to 0.34 to 0.82 of the prior between azimuths of 30 and 75 degrees and not at all on the minor axis; both together are at most 5 percent narrower than the stars alone (C-0052). The velocity does not use the dust, so it checks the assumption that the dust lies with the gas: with the dust 0.15 kpc off the gas the stellar posterior fails (coverage 0.36) and the velocity one does not (0.89) (C-0053). Fitting the rotation amplitude from the cells of a ring and adding a coherent non-circular pattern of the same rms do not remove this leverage: widths 0.94 of those with a prior, coverage 0.915 (C-0056). Left untested: a warp, a coherent pattern larger than the assumed noise, several HI components along a line of sight.

**On real data (PHAT catalogue, three bricks).** In an aperture of 81 arcseconds at 10.6 kpc the catalogue holds 0.465 of the stars that a template of the Sun's neighbourhood predicts between F475W 22 and 27 (C-0044); the median over grids of nine apertures is 0.285 and 0.399 in two bricks (C-0046): an assumption of the early work was too rich in stars by a factor of two to three. A two-component fit of the colour of red giants reproduces the geometry of a thick disc at 77 degrees in brick 15 within 0.12 in 36 cells with enough reddening, with little leverage because the brick lies on the major axis (C-0050); brick 14, off the axis, has too little reddening for the test (9 of 93 cells, C-0055). Among the 23 bricks the Doppler shift has leverage (below 0.7 of the prior) at 6, at best 0.64; bricks 13 and 15 are not among them (C-0054).

**On the real HI of M31 (LGLBS v1.0, strict first-moment map of 24 arcsec; I-0022, I-0023).** With one rotation curve fitted in 5359 cells of a ring outside the footprint (model error 13.8 km/s, C-0061), the velocity narrows the offset in the 45 cells of bricks 15 and 14 only to 0.887 and 0.770 of the prior, the extinction to 0.31 to 0.33, both together at most 4 percent beyond the stars, and the velocity agrees with the stars in 45 of 45 cells (C-0062). With tilted rings fitted in the same ring (model error 10.9 km/s, C-0063) the leverage becomes 0.957 and 0.624 and the velocity misses the offset from the stars in 6 of 45 cells, 5 of them in one patch of brick 15 at 10 to 11 kpc (C-0064): either the gas is offset from the dust there by about 0.15 kpc, or non-circular motion of 15 to 20 km/s remains; these data cannot tell. The agreement is model-dependent, so the velocity does not yet confirm that the dust follows the gas.

## What is missing

The cube of M31 (15.5 GB) was not downloaded; the real-data comparison uses the strict first-moment map. The velocity result on the synthetic disc is optimistic in the ways listed; the published reddened-fraction map was not compared; the synthetic disc is not M31; one HI layer per line of sight; the model error of the real HI is an upper bound because the calibration assumes a flat disc; a warp was not fitted (T-0028).

## What we ask of a reader

1. Is the formulation right, and is it already done for M31 or another inclined disc (a reference we missed)?
2. Is the dust-follows-gas assumption the right weakest point, and is the velocity check of it meaningful for real HI (several components, warps, streaming)?
3. Which public HI cube of M31 and which comparison with 3D-Barolo or FAT would you trust?

Code, tables, records and the journal: https://github.com/clickbytes/GERG (branches version/0.1 to 0.23). Every table is regenerated by one script and checked by a test; the synthetic tables were regenerated byte for byte on a clean clone (I-0018, C-0057) and on the four runners of the CI (I-0019, C-0058).
