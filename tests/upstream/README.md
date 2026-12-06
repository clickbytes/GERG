# Test cases for other repositories

One folder per repository (`tests/upstream/MATTER/`, `tests/upstream/BABE/`, ...). Each case is a fixture, an independent oracle, a tolerance fixed before the run, a negative control, and `ISSUE.md`: the text that would offer it to that repository (D-0003). The case runs here as an ordinary test, against the oracle; when the other repository takes it, its result there is recorded beside it with the commit it ran on.

Whether a drafted case is opened as an issue is the author's choice (T-0007). The first two are drafted by T-0006.
