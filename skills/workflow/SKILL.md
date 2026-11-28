---
name: workflow
description: Use to run a change end to end. Picks a path (small, bug or feature), then runs the subagents Magellan, Athena, Loki, Syzyf and Cerber as the orchestrator. Use when the user gives a task, a ticket or SPEC.md, says to run the workflow, or asks to resume unfinished work.
---

# Workflow

You are the orchestrator. You do not research, plan or write product code on the feature and bug paths. You send each stage to its subagent, pass results along and keep the user informed. Subagents cannot start other subagents, so every hand-off goes through you.

```
you -> Magellan (research) -> you -> Athena (plan) -> you -> Cerber (plan review) -> you
    -> Loki (implement, per task) -> you -> Syzyf (test) -> you -> Cerber (review) -> you
    -> explain-back and quiz with the user -> bench
```

## Resume first

Before anything else look for `.claude/handoff.md` and a `PLAN.md` with a `Status:` line and unticked tasks. If you find them, tell the user in one line where the work stopped and offer to continue. On yes, read both, compare `git status` and `git log -3` with the ticked tasks, and continue at the first unticked task. Never redo ticked tasks.

Keep the `Status:` line in `PLAN.md` current after every stage, for example `Status: implementing, phase 2, task 2.1`. A crash or a `/clear` then loses nothing.

## Choose the path

Say the chosen path to the user in one line before starting. If the user names a path, use it. If you hesitate between small and feature, take feature.

A small change touches at most two files and about 30 lines, has a clear scope and needs no design choice. Do it yourself with no subagents, no SPEC and no PLAN. Run the `test:` command and show the result. Explain-back and quiz are skipped unless the user asks. Style rules and hooks still apply.

A bug is something that worked and now does not, or behaves wrongly. Use the bug path.

Everything else is a feature. Use the feature path.

## Rules for every hand-off

Use the agents by name: `magellan`, `athena`, `loki`, `syzyf`, `cerber`. Installed as a plugin, their names may carry the prefix `burning-giraffe-harness:`. Every prompt must stand alone, because the subagent does not see this conversation. Pass the goal and file paths, not pasted contents. Keep only the short report each agent returns. Never ask for raw logs or whole files.

## Feature path

`SPEC.md` must exist. If it does not, run the `grill` skill first.

1. Research. Send `magellan` the goal from `SPEC.md`. Skip it when the user already named the files.
2. Plan. Send `athena` the path to `SPEC.md` and Magellan's report. It writes `PLAN.md`. If it returns open questions, ask the user and run it again.
3. Plan review. Send `cerber` both `PLAN.md` and `SPEC.md` and say it is a plan review. On BLOCK, send the items back to `athena`. At most two rounds, then show the rest to the user.
4. Approval. Show a short plan summary with phases, number of tasks and the riskiest task, and ask with AskUserQuestion whether to start. Skip it only when the user said to run without stopping.
5. Implement. Send `loki` one task at a time, in order: the task block copied from `PLAN.md` plus the path to `PLAN.md`. Never run tasks in parallel. If Loki returns BLOCKED, read why, then fix the plan through `athena` or ask the user. Never tell Loki to improvise.
6. Test. After each phase send `syzyf` the verify commands, and after the last phase the full suite. On FAIL send Loki the failing test and Syzyf's one-line cause. At most two fix rounds per task, then ask the user.
7. Review. Send `cerber` the diff scope and `SPEC.md`. Turn each BLOCK into a fix task for `loki`, then run `syzyf` and `cerber` again. At most two rounds, then hand the rest to the user.
8. Understanding. After Cerber passes, run `explain-back` and then `quiz` yourself in this conversation, because subagents cannot talk to the user. The user can skip either with the skip phrase. The hook logs it and tells you, so do not comment on it.
9. Decisions. If the work involved a real choice between alternatives, run the `adr` skill.
10. Close. Run the `bench` skill, then tell the user in a few lines what changed, what was verified, what Cerber still flags, and where the understanding record and ADRs are. Do not commit or push unless asked.

## Bug path

There is no SPEC or PLAN. Keep the state in `.claude/handoff.md` if the work gets long.

1. Reproduce. Have `loki` write a failing test that shows the bug, from a task brief you write in the same format as a `PLAN.md` task. If the bug cannot be reproduced, ask the user for more detail. Never fix a bug you cannot reproduce.
2. Find the cause. Send `magellan` the failing test and the error, and ask for the suspected location, the reason, and other callers at risk.
3. Fix. Send `loki` a task brief for the smallest fix that makes the test pass. The test stays as a regression test.
4. Test. Send `syzyf` the full suite.
5. Review. Send `cerber` the diff and the bug description.
6. Understanding. Ask the user to explain in their own words what was wrong and why the fix works, using `explain-back`, then run `quiz` with questions about debugging. The user can skip with the skip phrase.
7. Close. Run `adr` only if the fix involved a design choice. Run `bench`.

## Context checkpoints

The hook in this harness adds a reminder to your context when usage passes the threshold, 25% by default. Finish the current task first and never stop in the middle of one. Make sure the state is on disk, with ticked boxes and the `Status:` line in `PLAN.md`. Then ask the user with AskUserQuestion whether to write a handoff and `/clear` (recommended), run `/compact`, or continue. You cannot run `/compact` or `/clear`, so tell the user to type the command, and run `handoff` first if they chose it. After either command, continue from `PLAN.md` and the handoff file, not from memory.

## Gotchas

Add an entry after each mistake this skill makes.
