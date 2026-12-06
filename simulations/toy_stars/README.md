# toy_stars

The generator of the stars of I-0004 (Q-0008): resolved stars along a line of sight through a dust sheet; a star lower than the dust is reddened by a colour shift, with intrinsic scatter and photometric error. `star_scenes.py` reads `analysis/q0008/manifest.json`. It shares no code with `src/andromeda/tomography/stars.py`. The cloud for the kinematic part comes from `simulations/toy_disc/`.

Command: `python analysis/q0008/run.py`. The colour shift, the scatter and the star counts are not measurements of M31 (Q-0004, T-0013).
