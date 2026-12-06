# toy_los

The generator of the toy scenes of I-0001 (Q-0002): one line of sight, eight depth cells, an H-alpha and an H-beta line, an optional dust screen in cell 4. `generate.py` reads `analysis/q0002/manifest.json` and builds noise-free and noisy spectra by direct summation. It shares no code with `src/andromeda`, so the solver is not run against its own forward model.

Command: `python analysis/q0002/run.py` runs every scene over seeds 0 to 199. Check: `tests/test_q0002.py`. The toy parameters (optical depths, signal to noise, intrinsic line ratio) are not measurements; a result from here is about this toy only and changes the status of no observation.
