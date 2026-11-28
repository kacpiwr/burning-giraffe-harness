---
name: handoff
description: Use before the user runs /clear or ends a session in the middle of work, or when the workflow asks for a context checkpoint. Writes a short state file so a fresh session can continue without the old conversation.
---

# Handoff

Write `.claude/handoff.md` in 10 to 20 lines and ask before overwriting one that is newer than the current work. Use facts only, with no code, and point to files instead of pasting them.

```
# Handoff <date>
Goal: <one line>
Stage: <research | plan | implement | test | review>, task <id>
Done: <finished work, with PLAN.md task ids>
Decisions: <choices made and why, one line each>
Files touched: <paths>
Next step: <the single next action>
Open: <questions or blockers>
```

Then tell the user to type `/clear` and to start the next session with `Read .claude/handoff.md and PLAN.md and continue.` The workflow skill resumes from exactly those two files.

## Gotchas

Add an entry after each mistake this skill makes.
