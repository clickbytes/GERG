# Simulations

Generators of synthetic scenes and synthetic observations, one folder per model, `simulations/<model>/`, each with a README stating the question it serves, its parameters, the command and the check (analysis/README.md, section *Simulations*).

The generators used for validation share no code with the observation operator used in fitting (docs/VALIDATION.md, inverse crime). An independent engine from another repository (BABE) enters only under D-0003.

A simulation changes the status of no observation. Its values carry the status `simulated` (docs/DATA.md).
