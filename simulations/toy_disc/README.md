# toy_disc

The generator of the clouds of I-0003 (Q-0007): one compact gas cloud in a flat-rotation disc, placed in the galactic frame, carried to the sky by rotation matrices, with a line-of-sight velocity from circular motion plus a random offset and a Gaussian line with noise. `disc_scenes.py` reads `analysis/q0007/manifest.json`. It shares no code with `src/andromeda/tomography/disc.py`, which uses a closed form of the same geometry; `tests/test_q0007.py` checks that the two agree.

Command: `python analysis/q0007/run.py`. Toy parameters (rotation speed, scale height, random velocity, signal to noise) are not measurements of M31 (T-0005); a result from here is about this toy only.
