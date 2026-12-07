# Notes for Claude

- Read [AGENTS.md](AGENTS.md) before committing, branching or recording anything, and [build/BRIEF.md](build/BRIEF.md) for the state. This file adds nothing to them; it exists so that they are found.
- [FINDINGS.md](FINDINGS.md) says what is known, what is not (novelty is `unknown`), and the actions that close the plan (C1 and C2 are the author's; nothing is sent or published by an agent). Read it when resuming and update it when a finding or an action changes.
- Everything in the repository is written in English. The user may write to you in Polish; answer in the language you are addressed in.
- `python build.py --check` before every commit. Never hand-edit a generated file.
- Every new result is a claim record with its evidence. Keep assumed and derived claims apart. Never delete or renumber a record.
- The procedures are written as skills under `.claude/skills/`, so that they are followed and not remembered: `record`, `iteration`, `version-bump`, `integrate-review`.
- Work may be split among models of different capability; the roles and rules are in [AGENTS.md](AGENTS.md#dividing-work-among-models).
- GERG keeps a journal (D-0004): read the newest file in `journal/` when resuming, open a session with `python tools/journal.py`, and close it with every open thread named as a task or question. The domain rules are in the GERG section of AGENTS.md.
