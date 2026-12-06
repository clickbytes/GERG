# Consolidation review at iteration 0.9, 2026-12-07

**From:** the project (an agent, Claude Sonnet 5.5), re-reading what iterations 0.6 to 0.8 produced and the assumptions of 0.1 to 0.8.
**Why:** the plan (docs/PLAN.md) asks for a consolidation at 0.9, after the first measured limit and before the next stage.
**Scope:** claims C-0028 to C-0042, decisions D-0011, iterations I-0006 to I-0008, the saved tables and the tests.

## What was checked

- 19 numbers typed in C-0033, C-0034 and C-0037 to C-0041 were recomputed from the tables by `analysis/q0010/check.py`. Three differed and were corrected (C-0043). The corrections are a rounding, a range taken over six of ten bins, and a range taken at one inclination.
- The statements of C-0028 to C-0030 and C-0032 are not computed from a table in the repository: they are readings of pages through a tool and are compared only with what the tool reported (statement_check `found` or `found in part`, abstract or table level). That check was done by hand at the time and is not repeated.

## Errors

| Where | What was wrong | Corrected |
| --- | --- | --- |
| claims/C-0034.md, C-0042.md, iterations/I-0007.md | ratio range 0.64 to 0.76 (should be 0.62 to 0.81); extinction 0.308 (0.307) | corrected |
| claims/C-0040.md | sd range 0.53 to 1.50 (0.46 to 1.50) | corrected |
| iterations/I-0006.md and q0004 | the prediction counted on PHAT for the northeast, the manifest did not carry its radial reach | recorded in the result of I-0006 |
| analysis/q0005 (first fetches) | synchronous and then asynchronous TAP stopped at 50,000 rows without a warning | discarded before analysis; recorded in I-0007 |

## Overclaims and predictions that failed

| Where | What | Status |
| --- | --- | --- |
| I-0008 | the prediction said the four bright bins would be identifiable and calibrated for any dust prior; they are not at 77 degrees with the dust unknown over two decades | result, C-0038 |
| I-0008 | bias at 77 degrees but none at 30 degrees; the scale height biases at all inclinations | result, C-0041 |
| I-0008 first run | a solver exact about geometry, approximate about the instrument, sharp and wrong | kept, C-0039, D-0011 |
| I-0006 | a literature-level audit; two layers (GALEX, HII spectroscopy) known only from search summaries | `secondary` in S-0022, S-0023 |
| I-0006 to I-0008 | the whole of 0.8 rests on C-0036: the disc has the dust and stars of the neighbourhood, G is F475W, completeness is a logistic curve. No claim says that the result applies to M31 | the changelog says "at the level of the luminosity function"; C-0036 is an assumption record |

## Assumptions still in force, and what tests each

| Assumption | Where | Tested by | Status |
| --- | --- | --- | --- |
| the template holds across the disc (stars and dust of the neighbourhood) | C-0036 | nothing; needs the dust map and real counts (T-0018, T-0020) | untested |
| dust and gas share a height | C-0023 | nothing | untested |
| toy priors of I-0003 and I-0004 (known screens, flat rotation curve) | C-0011 to C-0023 | the mismatched world of I-0008 varies the scale height, the dust layer, the gradient together | partly, not separated |
| Gaia selection: parallax over error above 10, M_G below 8, no zero-point | C-0033 | a published local luminosity function (T-0019) | untested |
| completeness is a two-parameter logistic curve | C-0036 | artificial star tests of PHAT and PHAST (T-0020) | untested |
| coverage on truths drawn from the model's own prior | C-0005, C-0011, C-0017, D-0008, D-0011 | by construction; the first run of 0.8 showed it can fail when the model is approximate | stated, not proven for real data |

## Drift

- The aim (D-0005) is unchanged. H1 (combining observables) has toy-scale support and now a measured limit: the dust density controls the stellar density at high inclination (C-0038). H2 (similarity through the selection function) has its first test case, the luminosity function, and a measured answer for it only. H3 stays answered (D-0009). H4 and H5 are untouched.
- No source was read beyond an abstract, and none of the three sources new in 0.6 beyond a summary. Every claim that uses a published number says so in its statement.
- The tests take about 15 minutes in total on this machine; the three heaviest tables (q0007, q0009 and the 0.1 scan) are not all regenerated in the tests. See "Not checked".

## Native work

D-0010 deferred native work past 0.8 on measured run times. The run of I-0008 took about eight minutes single-threaded on 135 to 1,750 nuisance points per cell, in numpy. It is the first run that would benefit from a kernel (the posterior over a nuisance grid), and the first for which the profile asks: not yet a reason to start, but T-0008 (the roofline) is the next step if 0.10 or T-0020 multiplies the grid.

## Not checked

- Numbers in iteration texts, the changelog and docs other than the listed claims.
- That the checks of C-0028 to C-0032 against pages hold against the full papers.
- The regeneration of q0009 in a test (it takes minutes); the tests check the saved table against the claims, not the run.
- The status of T-0001 and T-0002 (the author's): the repository now has a public address named by the author (GERG); the first push waits for the rename the author asked for.
