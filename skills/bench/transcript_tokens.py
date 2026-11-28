#!/usr/bin/env python3
"""Sum token usage from a Claude Code transcript (.jsonl). Usage: transcript_tokens.py <file>.
Counts each assistant message once (the last usage seen per message id)."""
import json, sys

FIELDS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")


def main(path):
    last = {}
    for n, line in enumerate(open(path, encoding="utf-8", errors="ignore")):
        try:
            e = json.loads(line)
        except Exception:
            continue
        msg = e.get("message") or {}
        u = msg.get("usage")
        if e.get("type") == "assistant" and isinstance(u, dict):
            last[msg.get("id") or f"line{n}"] = (bool(e.get("isSidechain")), u)
    out = {"main": dict.fromkeys(FIELDS, 0), "subagents": dict.fromkeys(FIELDS, 0), "messages": len(last)}
    for side, u in last.values():
        bucket = out["subagents" if side else "main"]
        for k in FIELDS:
            bucket[k] += int(u.get(k) or 0)
    print(json.dumps(out))


if len(sys.argv) != 2:
    sys.exit("usage: transcript_tokens.py <transcript.jsonl>")
main(sys.argv[1])
