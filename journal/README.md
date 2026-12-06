# Journal

The course of the work, one file per day (D-0004). The records say what the project knows; the journal says what was done to get there, in order, including what failed. It is how a session, of a person or an agent, resumes where the last one stopped.

## Rules

1. One file per day, `journal/YYYY-MM-DD.md`, whose first line is `# YYYY-MM-DD`. One section `## Session N: what it is for` per session.
2. A session names who worked (the author, or the agent and its model), the branch and the commit it started from.
3. Every session ends with `### Left open`. Each line there names a task (`T-NNNN`) or a question (`Q-NNNN`) of this repository, or the section reads `- nothing`. If a thread has no record yet, make one first: `python research.py new task "..."`.
4. Append only. A past entry is not rewritten; a correction is a new dated line saying what it corrects.
5. No claim lives here, and the journal is never cited as evidence. A finding becomes a record in the same session, and the journal names the record.
6. Identifiers of other repositories are written qualified, `MATTER:C-0028`; an unqualified identifier must exist here.

`python build.py --check` enforces 1, 3 and 6 (the check `journal`).

## Starting a session

```sh
python tools/journal.py --who "agent, MODEL" "what this session is for"
```

appends a skeleton to today's file with the branch and commit filled in:

```markdown
## Session 2: what this session is for

Who: agent, MODEL. Branch `version/0.1`, commit `abc1234`. Started 14:05 local time.

### Done
### Tried and failed
### Records made or changed
### Left open

- nothing
```

`Done` lists what was actually done, with the commands that matter. `Tried and failed` keeps dead ends, with the error or the reason, so that they are not walked twice. `Records made or changed` names identifiers. The conversation that led to a session may be in Polish; the journal is written in English, like the rest of the repository, and a quotation of the author keeps its original words.
