# Existing methods

**Status: current (iteration 0.2).** What was found, at abstract level at best, about methods that recover depth, 3D structure or thickness from position-velocity data and related observables. It is the output of Q-0003, from five recorded searches of a shallow tool (sources/searches/); an absence here is an absence with those queries, not a statement that something does not exist. Nothing below is read beyond its abstract, and most of it not that far.

| Method | Recovers | From | Prior or assumption | What it says it cannot do | Source (reading level) |
| --- | --- | --- | --- | --- | --- |
| 3D tilted-ring fit of cubes (3D-Barolo) | rotation curve, dispersion, per ring | emission-line cube | rings, a thin or modelled disc | needs about two resolution elements across and signal to noise above about 2 to 3; a unique velocity is not possible when a line of sight crosses the disc twice (thick or near edge-on discs) | S-0002 (abstract); the limits on crossing come from a search summary |
| Automated 3D tilted-ring fit (FAT) | rotation, inclination, scale height as free parameters | HI cube | tilted rings, automatic start | needs about eight beams across the major axis at 20 to 90 degrees without priors; velocity fields alone cannot fix the inclination of marginally resolved galaxies; can fail while flagging success (summary) | S-0019 (abstract); C-0010 |
| Monte Carlo kinematic distances | a distance posterior to a Galactic source | one velocity and a rotation curve | the rotation curve of the Galaxy | ambiguity near the tangent point | S-0017 (abstract) |
| Projection of 3D onto PPV in simulations | how structures in PPV map to structures in 3D | synthetic CO of simulated clouds | none: it is a test of the projection | about 40 percent uncertainty in mass, size and dispersion from superposition (paraphrase) | S-0016 (abstract) |
| Reddened fraction of stars | the thickness of a stellar disc | resolved stars, two bands | a thin dust midplane | the departure from 50 percent depends on thickness only under that assumption | S-0015 (abstract); C-0009 |
| Kinetic tomography | the ISM in position, distance and velocity | reddening in distance and line cubes | constant gas-to-dust ratio, or stellar absorption lines | Milky Way only so far: stellar distances are needed | S-0020 (not read; summary) |

## What the search leaves open

- **Not found in these searches:** a calibrated posterior or a Bayes factor for depth from PPV in an inclined disc; an identifiability test of thickness and inclination on mock cubes; a method that places dust among resolved stars to locate dust in depth in an external galaxy; an external-view reconstruction of 3D structure by forward-model inference; a comparison of the solar neighbourhood with regions of another galaxy. Each is only "not found".
- **Closest to the central programme:** arXiv 2606.14973, *The Milky Way as a distant galaxy: an IFU and panchromatic view* (T-0015), not yet read.
- **Depth for M31** appears in the literature as a thickness (C-0009) and in rotation models of the disc (S-0006, S-0007), not as a per-region depth posterior.

Baselines decided from this table: D-0007.
