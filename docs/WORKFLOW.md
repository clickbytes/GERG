# Workflow

**Status: current.** How work is done here, step by step, with the commands. The rules and their reasons are in [AGENTS.md](../AGENTS.md) and [FRAMEWORK.md](FRAMEWORK.md); this document is the practical path through them.

## 1. Setting up a machine

```sh
git clone https://github.com/clickbytes/ANDROMEDA.git      # address pending (T-0002)
cd ANDROMEDA
git config --global --add safe.directory "$(pwd)"           # on a disk that does not record ownership (D: here)
python init.py                                              # installs the commit gate and validates
python build.py --test                                      # every suite, before trusting the clone
```

Python 3.10 or later; nothing else is needed for the framework. The pipeline (from stage A01) adds numpy, scipy and astropy through `uv sync --locked` (T-0012). Native work (from A05) needs a C17 compiler, NASM, CUDA 13 and, for System V assembly, WSL2 (docs/NATIVE.md).

## 2. A session

Every session, of the author or of an agent:

1. **Resume.** Read `build/BRIEF.md` and the newest file in `journal/`. Run `python research.py work` to see what the project can do unaided and what waits for the author. Run `git status --short --branch`.
2. **Open the session in the journal.**
   ```sh
   python tools/journal.py --who "author" "what this session is for"
   ```
   An exploratory session starts its title with `Exploration:` (D-0006).
3. **Work.** Read one record with what it rests on: `python research.py context Q-0002`. When a new thread opens while something is unresolved, record the unresolved thing first: `python research.py new task "..."`.
4. **Record.** Every finding becomes a record in the same session (section 4). The journal names the record; it never holds the finding itself.
5. **Close the session.** Fill *Done*, *Tried and failed*, *Records made or changed* and *Left open*; every open thread names a task or a question.
6. **Check and commit.**
   ```sh
   python build.py            # regenerates the views and validates
   python research.py stat    # read it before writing the message
   git add -A && git commit -m "what was overturned, not only what was added"
   ```

## 3. Two kinds of work

| | Exploration (D-0006) | Confirmation (an iteration) |
| --- | --- | --- |
| purpose | find out what is there | decide one question |
| written before | nothing | prediction, threshold, baseline, negative control |
| where | journal; `research/explore-<topic>`; `analysis/explore/` | iteration record; `version/0.Y`; `analysis/<question-id>/` |
| produces | questions and tasks | claims, a decision, a release |
| data | anything | data the idea was not found in |

A pattern seen in exploration becomes a question; the question becomes an iteration; the iteration runs on data the pattern was not found in.

## 4. Recording

| You have ... | Make a ... | Command |
| --- | --- | --- |
| a statement that can be checked | claim | `python research.py new claim "TITLE" --type computation` |
| a fork in the thinking | question | `python research.py new question "TITLE"` |
| a thing owed | task | `python research.py new task "TITLE"` |
| a choice for the author | task of sort `decide` | `python research.py new task "TITLE" --sort decide --needs author` |
| a publication or dataset | source | add the entry to `references.bib`, then `python research.py new source "TITLE" --bibkey KEY` |
| a rule, a criterion, a definition | decision | `python research.py new decision "TITLE"` |

Change one field with `python research.py set ID FIELD VALUE`; it is undone if the validator refuses it. Never delete a record or reuse an identifier. A wrong claim becomes `refuted` or `withdrawn`, and a new claim says the right thing. Identifiers of other repositories are written `MATTER:C-0028`.

**A source** is found, recorded at `not read`, and raised to `abstract`, `extract` or `fulltext` only as it is actually read. Literature searches follow [LITERATURE.md](LITERATURE.md).

**A number** comes from a script with a row in `analysis/README.md` and a test that regenerates its table. It is quoted with its unit, its denominator and its date.

## 5. An iteration

```sh
python tools/release.py --open 0.Y --question Q-NNNN     # makes version/0.Y and the iteration record
```

1. Write *Prediction, written before the result*: each outcome and what it would mean, the threshold, the baseline, the negative control. Freeze the manifest in `analysis/<question-id>/manifest.json`. Commit both, alone.
2. Do the work on `version/0.Y` (and `research/<topic>` branches merged into it). Record inputs with versions and checksums, commands and seeds.
3. Close: fill *Result*, *Decision*, *What it opens*; record the claims; set the question's status; add the changelog entry with its direction (`[for]`, `[against]`, `[neutral]`).
4. `python tools/release.py --close`, then a pull request from `version/0.Y` to `main`, merged with a merge commit by the author. The merge is the release.

About every third iteration consolidates: checked claims are proved where possible, and claims of `unknown` novelty are searched in the literature. The skills under `.claude/skills/` (`iteration`, `record`, `version-bump`, `integrate-review`) walk through each of these.

## 6. Reviews

Before every change of the formulation, and after any outside review, the project re-reads itself for errors, drift and overclaims. A review is a dated file in `reviews/`, kept whole, with a row in `reviews/README.md`; corrections come first, additions second.

## 7. Other repositories

Read the other repository's AGENTS.md first. A test case is drafted under `tests/upstream/<repository>/` with its `ISSUE.md`; whether it is opened as an issue is the author's choice. Nothing is pushed to another repository from here. See [UPSTREAM.md](UPSTREAM.md).

## 8. Working with several agents

The roles and rules are in AGENTS.md, section *Dividing work among models*. In short: one orchestrator reserves identifiers and commits; executors get precise packets and never run git or record tools; every wave is reviewed by a model that did not write it; the author's part stays the author's.

## 9. What a report to the author contains

What was decided; what it changes in the aim or its lines of inquiry; where it leaves the order of docs/PLAN.md; what works and what does not; what remains unknown; the real metrics with their denominators; implementation and validation counted apart (ROADMAP.md); the commits of everything that ran; the commands to reproduce; the one recommended next step.
