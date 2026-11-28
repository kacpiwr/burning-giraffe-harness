---
name: adr
description: Use when a change involved a real decision such as an architecture, library or data model choice, a trade-off or a rejected alternative, at the end of the workflow or when the user asks to record a decision. Appends a short decision record to DECISIONS.md so the reason is not lost.
---

# ADR

Record why, not what. The code shows what changed. Only a record shows why it was done this way and what was rejected.

## When to record

Record a choice between real alternatives, a new dependency, a data model or API shape, a deliberate trade-off, or anything that would surprise a newcomer. Do not record renames, routine fixes or anything the diff explains by itself. If you are unsure, ask the user in one line whether it deserves a record.

## How to write it

Collect the decisions from `SPEC.md`, `PLAN.md`, the conversation and the diff. List up to three candidates and let the user confirm which to record. Write each entry from facts you have. If the reason or the rejected alternative is unknown, ask the user one question and never invent a rationale.

Append to `DECISIONS.md` in the project root, and create it with a `# Decisions` heading if it is missing. Never edit old entries. To change a decision, add a new entry that says `Supersedes: ADR-n`. Number from the last entry and keep each one under 12 lines.

```
## ADR-<n>: <decision in one line>
Date: <date>   Status: accepted | superseded by ADR-<m>
Context: <the problem and constraints, 1 to 3 lines>
Options: <A ... / B ... / chosen A>
Decision: <what was chosen and the main reason>
Consequences: <what gets easier, what gets harder, what to watch>
Links: <SPEC.md, PLAN.md, PR or commit if any>
```

## Gotchas

Add an entry after each mistake this skill makes.
