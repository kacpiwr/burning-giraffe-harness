"""Shared helpers for the burning-giraffe hooks."""
import json, os, re, sys


def read_input():
    try:
        return json.load(sys.stdin)
    except Exception:
        return {}


def project_dir(data):
    return data.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()


def config(pdir, key):
    """Read `key: value` from CLAUDE.md (e.g. `test: npm test`). Returns None if absent."""
    try:
        text = open(os.path.join(pdir, "CLAUDE.md"), encoding="utf-8").read()
    except OSError:
        return None
    m = re.search(r"(?mi)^[ \t>*-]*`?%s`?[ \t]*:[ \t]*(.+?)[ \t]*$" % re.escape(key), text)
    if not m:
        return None
    val = m.group(1).strip().strip("`").strip()
    return None if not val or val.startswith("<") else val


def understanding_dir(pdir):
    return os.path.join(pdir, ".claude", "understanding")


def gate_ok(pdir):
    """True if no workflow is active, or a record is newer than PLAN.md."""
    plan = os.path.join(pdir, "PLAN.md")
    if not os.path.exists(plan):
        return True
    udir = understanding_dir(pdir)
    plan_m = os.path.getmtime(plan)
    try:
        for name in os.listdir(udir):
            if name.endswith(".md") and os.path.getmtime(os.path.join(udir, name)) >= plan_m:
                return True
    except OSError:
        pass
    return False
