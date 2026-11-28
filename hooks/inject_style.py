#!/usr/bin/env python3
"""SessionStart and SubagentStart: add hooks/style.md to the context, plus the comment
rule chosen in CLAUDE.md (`comments: one-line | none | normal`, default one-line)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import read_input, project_dir, config

COMMENTS = {
    "one-line": "## Code comments\n\nAt most one line per comment, and only where the reason is not obvious. Never restate the code. No docstring essays, no banners.",
    "none": "## Code comments\n\nDo not add comments to code.",
    "normal": "",
}


def main():
    data = read_input()
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        text = open(os.path.join(here, "style.md"), encoding="utf-8").read().strip()
    except OSError:
        return
    mode = (config(project_dir(data), "comments") or "one-line").strip().lower()
    extra = COMMENTS.get(mode, COMMENTS["one-line"])
    if extra:
        text += "\n\n" + extra
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": data.get("hook_event_name", "SessionStart"),
        "additionalContext": text}}))


try:
    main()
except Exception:
    pass
sys.exit(0)
