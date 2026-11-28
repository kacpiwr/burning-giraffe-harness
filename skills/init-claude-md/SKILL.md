---
name: init-claude-md
description: Use when starting the harness in a new or existing project, or when the user asks to create or fix CLAUDE.md or the project rules. Reads the repo, finds the real test, lint and format commands, asks only what the repo cannot tell, and writes a short CLAUDE.md plus per language rules in .claude/rules.
---

# Init CLAUDE.md

Give the agent what it cannot work out alone and leave out the rest. The result must be short, true and readable by the hooks.

## Read the repo first

Look before you ask. Read `package.json`, `pyproject.toml`, `Makefile`, `Cargo.toml`, `go.mod`, lock files, the CI config in `.github/workflows`, the README, the top two levels of the directory tree, and an existing `CLAUDE.md` if there is one. CI is the best source for the real test and lint commands, because it is the only place that runs them reliably.

Find the commands for test, lint, format, typecheck, build and dev. Check that each one exists, for example that the script is in `package.json` or the tool is in the config. Do not run the test suite. If you cannot find a command, leave the key out. Never invent one.

## Ask only what the repo cannot say

Use AskUserQuestion, and put all questions in one call. Ask which tracker the project uses (`github`, `jira`, `linear` or `none`) and its repo, project key or board name. Ask which comment rule to use, `one-line` (default), `none` or `normal`. Ask about conventions only when the repo shows two competing styles or none at all.

## Write CLAUDE.md

Start from `assets/CLAUDE.template.md` in this skill's folder. Fill it from what you found, and delete every key or line you could not fill. Never leave a placeholder in the file, because the hooks would run it as a command.

The hooks read the keys `test:`, `lint:`, `format:` and `comments:` from lines that start with the key. Write each one on its own line, in the form `key: command`. Use `{file}` in `lint:` and `format:` only when the tool can run on a single file, for example `npx eslint {file}` or `ruff format {file}`. Leave `format:` out for tools that only run on a whole project.

Keep the file under 150 lines and aim for far fewer. Write only what the agent cannot infer by reading the code. Skip obvious conventions, long architecture essays and anything that will be stale next month. Do not use `@import` to look shorter, because it does not save context. The writing rules in `hooks/style.md` apply to this file too.

## Rules per language

When the project has real conventions for a language or an area, put them in `.claude/rules/<name>.md` and not in CLAUDE.md. Each rules file starts with a `paths` list so it loads only when matching files are touched.

```
---
paths:
  - "src/api/**/*.ts"
---
```

Make each rules file short and specific. Check the glob against the real tree, because a broken `paths` entry makes the rules load all the time.

## Existing files

Never overwrite an existing `CLAUDE.md` or rules file. Show the user the sections you would add or change, in a few lines, and merge only after they agree. Keep their wording where it is still correct.

## Check and report

Run the commands you wrote through the hooks' own parser to confirm that each key is read back, with `python3 hooks/common.py`-style logic or by reading the file once more. Then tell the user in a few lines what you wrote, what you left out because it was missing, and what to confirm. Mention that the first real run of the workflow will show which keys are wrong.

## Gotchas

Add an entry after each mistake this skill makes.
