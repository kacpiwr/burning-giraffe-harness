---
name: bench
description: Use at the end of a workflow run, or when the user asks what a task cost, to log a benchmark record with path, token totals, fix rounds and review result, and to compare a run with the harness against a baseline without it.
---

# Bench

The harness has to prove what it changes. This skill records every run in `.claude/benchmark.jsonl` so that runs can be compared later.

## Record a run

Find the transcript path in the latest `session` line of `.claude/harness-usage.jsonl`. Run `python3 transcript_tokens.py <transcript>` from this skill's folder. It returns token totals for the main conversation and for subagents.

Append one JSON line to `.claude/benchmark.jsonl` with the date, a one line task description, the path (`small`, `bug`, `feature` or `baseline`), the token totals, the subagent counts from the usage log since the session started, the number of fix rounds, the number of Cerber BLOCK findings, whether the tests pass, and the output of `git diff --shortstat` against the base.

Tell the user one line with the path and the token totals. Do not print the whole record.

## Compare with a baseline

Run the same task twice from the same commit, once with the harness and once with the plugin disabled, on the same model and effort. Log the second run with the path `baseline`. Ask the user to paste the cost lines from `/usage` for both, because you cannot see them. Compare the tokens, the cost, whether tests pass, how many problems the review found, and how many minutes the user spent.

## Rules

Take tokens only from transcripts. Never convert them to money, because prices change. One pair of runs proves nothing, so say that five tasks in pairs is the minimum before drawing a conclusion.

## Gotchas

Add an entry after each mistake this skill makes.
