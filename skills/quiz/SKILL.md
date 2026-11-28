---
name: quiz
description: Use after a change is implemented to quiz the user with 3 to 5 short questions about the code that changed, mostly about debugging and reading code. Part of the workflow's understanding gate, after explain-back. Also use when the user asks for a quiz on a change or a part of the codebase.
---

# Quiz

The goal is to build understanding of code the user did not write. Debugging questions matter most, because that is where understanding drops hardest when an agent writes the code.

## Questions

Read the diff, or the files the user names. If `explain-back` found gaps, aim the first questions at them. Write three to five questions from the real code, each answerable by reading it. Mix debugging questions such as "What breaks if `X` returns null here?" or "This test fails with `Y`, where do you look first?", reading questions about the order of calls, and concept questions such as why `Z` happens before `W`. No trivia about names or syntax, and no question you could not answer from the code.

## Asking

Ask one question at a time and wait. Free text is fine, and a hint comes only when the user asks. After each answer reply in two or three lines. Say whether it was right, partly right or wrong, what really happens, and `path:line` to look at. Never reveal an answer before the user tries.

Close with one line on which area needs another look. Append the questions, the short answers and the weak spots to `.claude/understanding/<date>-<slug>.md`.

## Rules

Use the user's language and keep it short. "I don't know" is fine, so explain and move on without penalty. The user can stop at any question. Show a score only if the user asks.

The user can skip with the skip phrase defined in `hooks/skip_phrase.py`. The hook logs the skip and tells you. When that happened, do not run this skill and do not comment on the phrase.

## Gotchas

Add an entry after each mistake this skill makes.
