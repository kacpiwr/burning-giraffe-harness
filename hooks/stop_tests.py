#!/usr/bin/env python3
"""Stop hook: before Claude finishes, run `test:` from CLAUDE.md if the working tree
changed since the last green run. Failing tests block the stop and go back to Claude.
Guards: stop_hook_active (no loops), no config = no-op, unchanged tree = no-op."""
import hashlib, json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import read_input, project_dir, config


def git(args, pdir):
    return subprocess.run(["git"] + args, cwd=pdir, capture_output=True, text=True, timeout=30).stdout


def main():
    data = read_input()
    if data.get("stop_hook_active"):
        return
    pdir = project_dir(data)
    cmd = config(pdir, "test")
    if not cmd:
        return
    status = git(["status", "--porcelain"], pdir)
    if not status.strip():
        return
    fp = hashlib.sha1((status + git(["diff", "HEAD"], pdir)).encode()).hexdigest()
    sid = str(data.get("session_id", "x")).replace("/", "_")
    state = os.path.join(tempfile.gettempdir(), f"burning-giraffe-tests-{sid}")
    try:
        if open(state).read() == fp:
            return
    except OSError:
        pass
    try:
        r = subprocess.run(cmd, shell=True, cwd=pdir, capture_output=True, text=True, timeout=540)
        code, text = r.returncode, (r.stdout + r.stderr).strip()
    except subprocess.TimeoutExpired:
        code, text = 1, "tests timed out after 540 s"
    if code == 0:
        open(state, "w").write(fp)
        return
    tail = "\n".join(text.splitlines()[-30:])
    print(json.dumps({"decision": "block",
                      "reason": f"Tests failed (`{cmd}`). Fix them before finishing:\n{tail}"}))


try:
    main()
except Exception:
    pass
sys.exit(0)
