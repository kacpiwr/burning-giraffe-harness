#!/usr/bin/env python3
"""Context checkpoint hook.

Estimates how much of the context window the main conversation uses (from the last
assistant usage entry in the transcript) and, when it crosses a threshold, adds a
reminder for Claude to ask the user how to continue. Never blocks, always exits 0.

Env: BG_CTX_THRESHOLD (default 25, percent), BG_CTX_STEP (default 15, percent points
before asking again), BG_CTX_WINDOW (default 200000 tokens; set 1000000 for 1M models).
"""
import json, os, sys, tempfile

THRESHOLD = float(os.environ.get("BG_CTX_THRESHOLD", "25"))
STEP = float(os.environ.get("BG_CTX_STEP", "15"))
WINDOW = int(os.environ.get("BG_CTX_WINDOW", "200000"))


def last_usage(path):
    size = os.path.getsize(path)
    with open(path, "rb") as f:
        f.seek(max(0, size - 600_000))
        tail = f.read().decode("utf-8", errors="ignore")
    for line in reversed(tail.splitlines()):
        try:
            e = json.loads(line)
        except Exception:
            continue
        if e.get("isSidechain"):
            continue
        u = (e.get("message") or {}).get("usage")
        if e.get("type") == "assistant" and isinstance(u, dict):
            return sum(int(u.get(k) or 0) for k in (
                "input_tokens", "cache_read_input_tokens",
                "cache_creation_input_tokens", "output_tokens"))
    return None


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    path = data.get("transcript_path")
    if not path or not os.path.exists(path):
        return
    used = last_usage(path)
    if used is None:
        return
    pct = used * 100.0 / WINDOW
    sid = str(data.get("session_id", "x")).replace("/", "_")
    state = os.path.join(tempfile.gettempdir(), f"burning-giraffe-ctx-{sid}.json")
    last = None
    try:
        with open(state) as f:
            last = json.load(f).get("asked_at")
    except Exception:
        pass
    if pct < THRESHOLD - 5:  # after /clear or /compact: re-arm
        if last is not None:
            try:
                os.remove(state)
            except OSError:
                pass
        return
    if pct < THRESHOLD or (last is not None and pct < last + STEP):
        return
    with open(state, "w") as f:
        json.dump({"asked_at": pct}, f)
    msg = (
        f"Context checkpoint: about {pct:.0f}% of the context window is used "
        f"(threshold {THRESHOLD:.0f}%). At the next natural pause, not in the middle of a task, "
        "stop and ask the user with AskUserQuestion how to continue: write a handoff "
        "(the handoff skill) and then run /clear [recommended], run /compact now, or continue. "
        "You cannot run /compact or /clear yourself: tell the user to type it. "
        "Make sure the state is on disk first (ticked boxes in PLAN.md)."
    )
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": data.get("hook_event_name", "UserPromptSubmit"),
        "additionalContext": msg}}))


try:
    main()
except Exception:
    pass
sys.exit(0)
