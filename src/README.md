# src

The Python package `andromeda`, from stage A01 (docs/ROADMAP.md). Empty until the first iteration needs reusable code: an analysis that needs a function writes it here, with its test, rather than inside the analysis.

Planned subpackages (docs/ARCHITECTURE.md, section 2): `spectral`, `observer`, `tomography`, `timeline`, `amrm`, `solr`, `complexity`, `atlas`, and `adapters` for the author's other repositories once one is imported (D-0003). A subpackage is created by the first code that needs it, not ahead of it.

When the package appears, `pyproject.toml` gains a build backend and its dependencies (numpy, scipy, astropy), pinned with `uv lock`.
