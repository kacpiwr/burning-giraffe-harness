#!/usr/bin/env python3
"""Append skill and subagent usage to .claude/harness-usage.jsonl (for the benchmark)."""
import datetime, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import read_input, project_dir


def main():
    data = read_input()
    ev = data.get("hook_event_name", "")
    ti = data.get("tool_input") or {}
    if ev == "SessionStart":
        pdir = project_dir(data)
        os.makedirs(os.path.join(pdir, ".claude"), exist_ok=True)
        rec = {"ts": datetime.datetime.now().isoformat(timespec="seconds"), "kind": "session",
               "session": data.get("session_id", ""), "transcript": data.get("transcript_path", "")}
        with open(os.path.join(pdir, ".claude", "harness-usage.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        return
    if ev == "SubagentStart":
        kind, name = "subagent", data.get("agent_type", "")
    elif data.get("tool_name") == "Skill":
        kind, name = "skill", ti.get("skill") or ti.get("name") or ""
    else:
        return
    if not name:
        return
    pdir = project_dir(data)
    os.makedirs(os.path.join(pdir, ".claude"), exist_ok=True)
    rec = {"ts": datetime.datetime.now().isoformat(timespec="seconds"),
           "kind": kind, "name": name, "session": data.get("session_id", "")}
    with open(os.path.join(pdir, ".claude", "harness-usage.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")


try:
    main()
except Exception:
    pass
sys.exit(0)
