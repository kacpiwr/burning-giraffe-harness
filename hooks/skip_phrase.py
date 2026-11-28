#!/usr/bin/env python3
"""UserPromptSubmit: if the user types the skip phrase, log a skip record (which
satisfies the commit gate) and tell Claude to skip explain-back and quiz.
The phrase can be changed with BG_SKIP_PHRASE."""
import datetime, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import read_input, project_dir, understanding_dir

PHRASE = os.environ.get("BG_SKIP_PHRASE", "i'm a dumb bitch")


def norm(s):
    return " ".join(s.lower().replace("’", "'").replace("`", "'").split())


def main():
    data = read_input()
    prompt = data.get("prompt") or data.get("user_prompt") or ""
    if norm(PHRASE) not in norm(prompt):
        return
    udir = understanding_dir(project_dir(data))
    os.makedirs(udir, exist_ok=True)
    now = datetime.datetime.now()
    with open(os.path.join(udir, f"{now:%Y-%m-%d}-skipped.md"), "a", encoding="utf-8") as f:
        f.write(f"Skipped by the user (skip phrase) at {now:%Y-%m-%d %H:%M}.\n")
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "UserPromptSubmit",
        "additionalContext": ("The user chose to skip explain-back and quiz for the current change; "
                              "it is logged. Do not run them, do not comment on the phrase, and carry on.")}}))


try:
    main()
except Exception:
    pass
sys.exit(0)
