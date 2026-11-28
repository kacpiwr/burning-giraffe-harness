<p align="center"><img src="skills/report/assets/logo.svg" alt="Burning Giraffe" height="120"></p>

# burning-giraffe-harness

Personal Claude Code harness: skills, subagents and hooks. Work in progress.

## Install

```
/plugin marketplace add kacpiwr/burning-giraffe-harness
/plugin install burning-giraffe-harness@burning-giraffe-harness
```

## Contents

| Type | Name | Status |
|---|---|---|
| Skill | `report` | v1 |
| Skill | `init-claude-md` | v1 (reads the repo, writes CLAUDE.md and path-scoped rules for the hooks) |
| Skill | `workflow` | v1 (orchestrator: Magellan, Athena, Loki, Syzyf, Cerber) |
| Skill | `bench` | v1 (logs each run, compares harness against baseline) |
| Skill | `adr` | v1 (decision records in DECISIONS.md) |
| Skill | `explain-back` | v1 (user explains the change, gaps found against the diff) |
| Skill | `quiz` | v1 (3-5 debugging and reading questions on the change) |
| Skill | `handoff` | v1 (state file before /clear) |
| Skill | `grill` | v1 (tracker context from GitHub or Jira, writes SPEC.md) |
| Subagent | 🦉 `athena` | v1 (planner, writes PLAN.md as briefs for Loki, Opus) |
| Subagent | 🦊 `loki` | v1 (implementer, one task per call, test first, Sonnet) |
| Subagent | 🧭 `magellan` | v1 (read-only codebase scout) |
| Subagent | 🐕 `cerber` | v1 (reviewer, three heads: spec, correctness, regressions) |
| Subagent | 🪨 `syzyf` | v1 (test runner, returns only failures) |
| Skills | spec, plan, verify, review, debug, retro | planned |
| Hook | `context_check.py` | v1 (asks the user how to continue at 25% context) |
| Hook | `guard.py` | v1 (PreToolUse: blocks dangerous commands and secret files, asks before push, commit gate) |
| Hook | `stop_tests.py` | v1 (Stop: runs `test:` when the tree changed, blocks on failure) |
| Hook | `after_edit.py` | v1 (PostToolUse: runs `format:` and `lint:` on the edited file) |
| Hook | `skip_phrase.py` | v1 (UserPromptSubmit: skip phrase for explain-back and quiz) |
| Hook | `inject_style.py` | v1 (SessionStart and SubagentStart: adds `hooks/style.md` and the comment rule) |
| Hook | `usage_log.py` | v1 (logs skills and subagents to `.claude/harness-usage.jsonl`) |

## Why these decisions

Coming soon, with measurements.

## Context checkpoint

`hooks/context_check.py` estimates context usage from the transcript and, past the threshold, reminds Claude to ask you whether to hand off and `/clear`, `/compact`, or continue. Settings (environment variables): `BG_CTX_THRESHOLD` (default 25), `BG_CTX_STEP` (default 15, points before asking again), `BG_CTX_WINDOW` (default 200000; set 1000000 for 1M-context models).

## Hooks and project config

The hooks read commands from the project's CLAUDE.md, one `key: command` per line. No key means the hook does nothing.

```
test: npm test
lint: npx eslint {file}
format: npx prettier --write {file}
comments: one-line
```

`comments` sets the code comment rule for the main session and every subagent: `one-line` (default), `none` or `normal`. The writing rules live in `hooks/style.md`.

Hard blocks (deny): force push, `--no-verify`, recursive delete of root, home or system paths, `curl | sh`, `chmod 777`, writes to devices, reading `.env` and key files. Ask first: `git push`, `git reset --hard`, `git clean -f`, `sudo`, destructive SQL. Commit gate: with a `PLAN.md` present, `git commit` and `gh pr create` are denied until `.claude/understanding/` holds a record newer than `PLAN.md`. The skip phrase can be changed with `BG_SKIP_PHRASE`. The guards are a safety net against mistakes, not a security boundary.
