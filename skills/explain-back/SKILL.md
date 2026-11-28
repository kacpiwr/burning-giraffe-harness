---
name: explain-back
description: Use after a change is implemented and reviewed, before commit or PR, to make the user explain the change in their own words and find gaps in their understanding. Part of the workflow's understanding gate. Also use when the user asks to check whether they understand a change.
---

# Explain-back

The user must be able to defend this change. You do not explain it to them first. They explain it to you.

## Steps

Find what changed with `git diff` against the base branch, or from the tasks in `PLAN.md`. Read the diff yourself first and do not show or summarize it yet.

Ask the user, in their language, for a short explanation in their own words with three parts: what the change does, why it was done this way, and what could break. Send one message and wait. Offer no hints and no version of your own.

Then compare their explanation with the diff and `SPEC.md`. Reply in at most ten lines. Say what they got right in one line. Name each gap or mistake with `path:line` and one sentence on what really happens. End with the one thing that matters most and was not mentioned. No grade, no praise padding, no lecture, and do not rewrite their explanation.

Write `.claude/understanding/<date>-<slug>.md` with the scope, the user's explanation in their own words and the gaps. It also serves as the record of intent for the change. If you found gaps, offer to run the `quiz` skill on exactly those areas.

## Rules

The user can skip with the skip phrase defined in `hooks/skip_phrase.py`. The hook logs the skip and tells you. When that happened, do not run this skill and do not comment on the phrase. Any other plain skip request is also accepted without argument, and you log `skipped` with the date.

"I don't know" is a valid answer. Explain that part briefly and go on. You are checking the change, not grading the person.

## Gotchas

Add an entry after each mistake this skill makes.
