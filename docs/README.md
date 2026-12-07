# Documents

The design of GERG, by subject. Start with [WORKFLOW.md](WORKFLOW.md) to work here, and with [HYPOTHESIS.md](../HYPOTHESIS.md) for the aim. These documents describe *how* the programme intends to work; what it *knows* is in the records (`claims/`, `questions/`, `decisions/`, `tasks/`, `sources/`, `iterations/`), and what was done day by day is in [`journal/`](../journal/README.md). A design document never states a result: where it needs a number, it names the record or the script that holds it.

| Document | What it holds | Status |
| --- | --- | --- |
| [WORKFLOW.md](WORKFLOW.md) | how a session, a record, an exploration, an iteration and a review are done, with the commands | current |
| [ARCHITECTURE.md](ARCHITECTURE.md) | the layout of the repository, the layers of the software, how data flows, where each kind of file goes | current |
| [MODELS.md](MODELS.md) | the reconstruction problem: hidden state, observation operator, PPV and PPP, frames and time, the candidate models M0 to M8 | proposal |
| [VALIDATION.md](VALIDATION.md) | the Synthetic Observer, preregistration, metrics, negative controls, inverse crime | proposal |
| [M31.md](M31.md) | the first target: working parameters, scales, candidate regions, coverage to fill | proposal |
| [SOL-R.md](SOL-R.md) | the template of an environment, its layers, and the working indices MCI, SSI, ESI | proposal |
| [DATA.md](DATA.md) | the contract of a data record, formats, the queue of datasets to audit | proposal |
| [NATIVE.md](NATIVE.md) | the native compute framework: machine, kernel contract, backends, determinism, the gate for assembly | proposal; T-0003, T-0004 open |
| [METHODS.md](METHODS.md) | existing methods that recover depth or 3D structure from velocity data, with their stated limits (output of Q-0003) | current |
| [LITERATURE.md](LITERATURE.md) | how searches and sources are recorded, the reading list, the searches still owed | current |
| [UPSTREAM.md](UPSTREAM.md) | the author's other repositories: audit of 2026-12-06, role of each, test cases queued, when each may become a submodule | current (D-0003) |
| [NEXT-STEPS.md](NEXT-STEPS.md) | the tree of the next steps of the Galactic Fingerprint, with the author's gates, the decision rules written before the results and the records that carry each node | current |
| [SUMMARY.md](SUMMARY.md) | two pages for an outside reader: the question, what is known, what was done with the numbers, what is missing; every number from a claim record | current (I-0018 onward) |
| [PROGRAMME-WINDOW.md](PROGRAMME-WINDOW.md) | the Galactic Fingerprint programme: the fingerprint of a region, the Window, branches A to I, the order and the boundaries (D-0015, D-0016) | current |
| [PLAN.md](PLAN.md) | the iterations 0.1 to 0.8 in order, with the steps of each, the work between them, the plan after the narrowing of D-0014 (section 8) and its table of iterations 0.12 to 0.26 | current |
| [ROADMAP.md](ROADMAP.md) | stages A00 to A11 with their gates, and how progress is counted | proposal |
| [GLOSSARY.md](GLOSSARY.md) | short definitions of terms of astronomy, inference, computing and the framework | current |
| [FRAMEWORK.md](FRAMEWORK.md) | why the research framework has the rules it has (from research-boilerplate) | inherited |
| [origin/](origin/README.md) | the two founding documents, in Polish, verbatim | frozen (D-0002) |

**Status** means: *current*, the document describes what is in force; *proposal*, the document describes a design not yet tested, which an iteration may change or drop; *frozen*, never edited.

A change of a proposal that the evidence forces is recorded as a decision and then made here, with the decision named in the changed paragraph.
