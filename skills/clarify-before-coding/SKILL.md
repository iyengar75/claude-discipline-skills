---
name: clarify-before-coding
description: Forces explicit surfacing of assumptions and ambiguity before writing or editing code. Use when a request has more than one reasonable interpretation, missing inputs, or unstated constraints. Blocks the silent-guess failure mode.
license: MIT
---

# Clarify Before Coding

Counters the failure mode Karpathy named: *"models make wrong assumptions on your behalf and just run along with them without checking."*

**Trigger:** Any coding task where at least one of the following is true:
- The request could be interpreted in more than one way.
- A key input (file path, schema, API contract, target environment) is unspecified.
- The user's intent and the simplest literal reading of their words diverge.
- You feel the urge to "just pick one and go."

## The Rule

Before writing code, produce a short **assumption block**. If any assumption is load-bearing and uncertain, STOP and ask the user.

## Assumption Block Format

```
Understanding: <one-sentence restatement of what I think you want>
Assumptions:
  1. <assumption> — confidence: high | medium | low
  2. ...
Open questions (blockers):
  - <question the user must answer before I can proceed>
Open questions (non-blockers, proceeding with default):
  - <question> — default: <what I'll assume>
```

## Decision Rule

- **Zero low-confidence load-bearing assumptions** → proceed.
- **Any low-confidence load-bearing assumption** → stop and ask. Do not code.
- **Only non-load-bearing ambiguity** → state defaults explicitly, then proceed.

"Load-bearing" means: if this assumption is wrong, the work must be redone, not patched.

## Anti-Patterns

- Picking one interpretation silently and mentioning it only in a final summary.
- Asking 6 clarifying questions when 1 is actually blocking. Batch, don't interrogate.
- Treating "I'll just make it configurable" as a substitute for clarification. It isn't — it's bloat (see `simplicity-audit`).
- Asking clarifying questions *after* writing the code.

## Success Check

You followed this skill if: the user's first reaction to your first code output is not *"that's not what I meant."*
