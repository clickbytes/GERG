#!/usr/bin/env python3
"""The journal (D-0004): open today's file and append a session skeleton. Standard library only.

    python tools/journal.py "what this session is for"     append a session to journal/YYYY-MM-DD.md
    python tools/journal.py --who "agent, Claude Opus 5.5" "TITLE"
    python tools/journal.py --path                         print the path of today's file and nothing else

The skeleton names the branch and the commit the session starts from. Fill it as the session goes;
before it ends, every thread left open names a task or a question (`python research.py new task "..."`),
or the section reads `- nothing`. `python build.py --check` refuses a session that does not.
"""

import datetime
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER = os.path.join(ROOT, "journal")

SESSION = """
## Session {n}: {title}

Who: {who}. Branch `{branch}`, commit `{commit}`. Started {time} local time.

### Done

-

### Tried and failed

-

### Records made or changed

-

### Left open

- nothing
"""


def git(*args):
    try:
        r = subprocess.run(["git"] + list(args), cwd=ROOT, capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else "none"
    except OSError:
        return "none"


def today_path(day=None):
    day = day or datetime.date.today().isoformat()
    return os.path.join(FOLDER, day + ".md"), day


def main(argv):
    path, day = today_path()
    if argv == ["--path"]:
        print(os.path.relpath(path, ROOT))
        return 0
    who = "REPLACE: the author, or the agent and its model"
    if "--who" in argv:
        i = argv.index("--who")
        if i + 1 >= len(argv):
            print(__doc__)
            return 1
        who = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if len(argv) != 1 or argv[0].startswith("-"):
        print(__doc__)
        return 1
    os.makedirs(FOLDER, exist_ok=True)
    text = ""
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            text = f.read()
    else:
        text = "# %s\n" % day
    n = len(re.findall(r"^## ", text, flags=re.M)) + 1
    text = text.rstrip("\n") + "\n" + SESSION.format(
        n=n, title=argv[0], who=who, branch=git("branch", "--show-current"),
        commit=git("rev-parse", "--short", "HEAD"), time=datetime.datetime.now().strftime("%H:%M"))
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("%s: session %d appended" % (os.path.relpath(path, ROOT), n))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
