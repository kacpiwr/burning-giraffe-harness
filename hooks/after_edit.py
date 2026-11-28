#!/usr/bin/env python3
"""PostToolUse after Edit|Write|MultiEdit: run `format:` then `lint:` from CLAUDE.md
on the edited file ({file} is replaced). Failures go back to Claude. No config = no-op."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import read_input, project_dir, config


def run(cmd, pdir):
    try:
        r = subprocess.run(cmd, shell=True, cwd=pdir, capture_output=True, text=True, timeout=30)
        return r.returncode, (r.stdout + r.stderr).strip()
    except subprocess.TimeoutExpired:
        return 1, "timed out after 30 s"


def main():
    data = read_input()
    ti = data.get("tool_input") or {}
    path = ti.get("file_path") or ""
    pdir = project_dir(data)
    if not path or not os.path.isfile(path):
        return
    if any(part in path.split(os.sep) for part in ("node_modules", ".git", "dist", "build")):
        return
    q = '"%s"' % path.replace('"', '\\"')
    fmt, lint = config(pdir, "format"), config(pdir, "lint")
    if fmt:
        run(fmt.replace("{file}", q), pdir)
    if lint:
        code, text = run(lint.replace("{file}", q), pdir)
        if code != 0:
            tail = "\n".join(text.splitlines()[-20:])
            print(json.dumps({"decision": "block",
                              "reason": f"Lint failed on {os.path.basename(path)}. Fix it:\n{tail}"}))


try:
    main()
except Exception:
    pass
sys.exit(0)
