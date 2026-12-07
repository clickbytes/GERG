# Existing methods

**Status: current (iteration 0.2).** What was found, at abstract level at best, about methods that recover depth, 3D structure or thickness from position-velocity data and related observables. It is the output of Q-0003, from five recorded searches of a shallow tool (sources/searches/); an absence here is an absence with those queries, not a statement that something does not exist. Nothing below is read beyond its abstract, and most of it not that far.

| Method | Recovers | From | Prior or assumption | What it says it cannot do | Source (reading level) |
| --- | --- | --- | --- | --- | --- |
| 3D tilted-ring fit of cubes (3D-Barolo) | rotation curve, dispersion, per ring | emission-line cube | rings, a thin or modelled disc | needs about two resolution elements across and signal to noise above about 2 to 3; a unique velocity is not possible when a line of sight crosses the disc twice (thick or near edge-on discs) | S-0002 (abstract); the limits on crossing come from a search summary |
| Automated 3D tilted-ring fit (FAT) | rotation, inclination, scale height as free parameters | HI cube | tilted rings, automatic start | needs about eight beams across the major axis at 20 to 90 degrees without priors; velocity fields alone cannot fix the inclination of marginally resolved galaxies; can fail while flagging success (summary) | S-0019 (abstract); C-0010 |
| Monte Carlo kinematic distances | a distance posterior to a Galactic source | one velocity and a rotation curve | the rotation curve of the Galaxy | ambiguity near the tangent point | S-0017 (abstract) |
| Projection of 3D onto PPV in simulations | how structures in PPV map to structures in 3D | synthetic CO of simulated clouds | none: it is a test of the projection | about 40 percent uncertainty in mass, size and dispersion from superposition (paraphrase) | S-0016 (abstract) |
| Reddened fraction of stars | the thickness of a stellar disc | resolved stars, two bands | a thin dust midplane | the departure from 50 percent depends on thickness only under that assumption | S-0015 (abstract); C-0009 |
| Tilted rings on a first-moment map (this programme) | a position angle, inclination and rotation per kiloparsec of a ring | the strict first-moment map of LGLBS at 24 arcsec, cells of 30 arcsec outside the footprint | a flat thin disc per ring, z_g = 0 in the fit | the error of 10.9 km/s includes any real offset; no free centre, no radial motion | S-0030 (read in full), C-0063 |
| Two-Gaussian decomposition of an aperture spectrum (this programme) | the centres of one or two components of the HI line in a cell | the LGLBS cube, 4.1 km/s channels | Gaussian shapes; the BIC chooses two almost always | which component is the disc is an assumption, and the result in PHAT brick 14 depends on it (C-0069) | S-0030 (read in full), C-0068 |
| Extinction of young stars sorted by HI velocity (SMC) | which HI velocity components lie in front of which | stars with radial velocity and a single-colour extinction, a GASKAP-HI cube | gas, dust and young stars coexist and share bulk kinematics | the order is not the same across the SMC (summary); no limit of identifiability stated in the part read | S-0024 (extract); C-0047 |
| Ray-tracing of starlight through HI velocity ranges (SMC) | whether higher or lower velocity HI is in front | polarisation of starlight, a GASKAP-HI cube, an extinction cube built from the column density | the HI velocity has a monotonic trend with physical distance, tested and not imposed | turbulence and small clouds can break the monotonic trend | S-0025 (extract) |
| Stellar extinction map of M31 | total line-of-sight extinction towards M31 stars | per-star template fits to PHAT and PHAST photometry | a thin dust layer; stars in front are unaffected | temperature and extinction are degenerate with two bands; the highly extinguished lines of sight are under-represented | S-0026 (extract) |
| Kinetic tomography | the ISM in position, distance and velocity | reddening in distance and line cubes | constant gas-to-dust ratio, or stellar absorption lines | Milky Way only so far: stellar distances are needed | S-0020 (not read; summary) |

## Update of 2026-12-07 (iteration 0.12)

Five more recorded searches (sources/searches/2026-12-07-*.md) and the reading of four more works, in part: the idea of ordering HI velocity components by stellar extinction exists for the SMC (C-0047, S-0024, S-0025), the extinction of the stars of M31 is mapped without velocity data (S-0026), the HI cubes of M31 are public at 0.4 km/s (S-0028), and no work was found that joins them for M31 (C-0048). The first three rows below were added by that iteration; the sources are read in part, not in full.

## What the search leaves open

- **Not found in these searches:** a calibrated posterior or a Bayes factor for depth from PPV in an inclined disc; an identifiability test of thickness and inclination on mock cubes; a method that places dust among resolved stars to locate dust in depth in an external galaxy; an external-view reconstruction of 3D structure by forward-model inference; a comparison of the solar neighbourhood with regions of another galaxy. Each is only "not found".
- **Closest to the central programme:** arXiv 2606.14973, *The Milky Way as a distant galaxy: an IFU and panchromatic view* (T-0015), not yet read.
- **Depth for M31** appears in the literature as a thickness (C-0009) and in rotation models of the disc (S-0006, S-0007), not as a per-region depth posterior.

Baselines decided from this table: D-0007.
