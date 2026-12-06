# The founding documents

Two documents written in Polish on 2026-12-06, at the end of the conversation in which the programme was conceived under the working name PARSEC. They are kept verbatim and never edited (D-0002, point 7). Where the documents in `docs/` differ from them, `docs/` is current; the differences known on 2026-12-06 are listed below.

| File | What it is | SHA-256 |
| --- | --- | --- |
| [ANDROMEDA_MASTER_RESEARCH.md](ANDROMEDA_MASTER_RESEARCH.md) | the technical specification: mission, hypotheses H1 to H5, SOL-R, M31, AMRM, time, Synthetic Observer, audit of the repositories, submodule policy, structure, roadmap | `d25f6d15f1b5ab4fc30fbbaafeef8f8f2fed6642a90995892f15749e1337bdf7` |
| [ANDROMEDA_CHAT_CONTEXT.md](ANDROMEDA_CHAT_CONTEXT.md) | the context and summary of the conversation, with a list of what the author fixed and what the assistant proposed (section 12) | `b78645de6af0c745433afe764a0bc66bdcf0c520db353f411bcbcdac097e9d62` |

Both were copied from `D:/Downloads/` of the reference workstation; a second copy there, `ANDROMEDA_MASTER_RESEARCH (1).md`, has the same checksum.

## What has changed since

| In the founding documents | Now | Where |
| --- | --- | --- |
| Eight repositories added as submodules from the start (sections 9 and 10 of the specification) | No submodule until the first import of code; repositories receive test cases first | D-0003, [UPSTREAM.md](../UPSTREAM.md) |
| MATTER as "the core of the data model, units, frames, provenance" | MATTER's semantics of unknown, absent, inapplicable and contradictory values is adopted as a contract; its runtime (a core of 32 entities) is not used for data | [UPSTREAM.md](../UPSTREAM.md), [DATA.md](../DATA.md) |
| The relation of GENESIS and BABE is open | BABE:T-0002 imports the historical GENESIS simulator; to be confirmed by the author | T-0009 |
| A licence may be missing ("brak licencji ... to blokada") | The repositories carry MIT and CC-BY-4.0 in `LICENSES/`, which GitHub does not detect; lifeform-wannabies carries none | [UPSTREAM.md](../UPSTREAM.md) |
| Reference workstation "16 rdzeni" | 10 cores (6 performance, 4 efficiency), 16 threads; AVX2 without AVX-512 | [NATIVE.md](../NATIVE.md) |
| `experiments/` and `results/` as top-level folders | Preregistration is the iteration record; manifests, scripts and results live in `analysis/` as the framework has it | [ARCHITECTURE.md](../ARCHITECTURE.md) |
| Hypotheses H1 to H5 with falsifiers | An aim to measure; H1 to H5 are lines of inquiry; falsifiers are written per iteration | D-0005 |
| Every step preregistered | Exploration allowed without preregistration; it makes questions, never claims | D-0006 |
| A demonstration ranking of regions, on synthetic numbers | Not carried over; it was never a measurement | ANDROMEDA_CHAT_CONTEXT.md, section 3 |
