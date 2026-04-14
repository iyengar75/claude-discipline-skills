---
name: goal-driven-loops
description: Converts imperative tasks into verifiable success criteria and iteration loops. Use at the start of any non-trivial task to define "done" in measurable terms, then loop against those criteria until they pass.
license: MIT
---

# Goal-Driven Loops

Counters the failure mode where an agent *thinks* it's finished but there's no verifiable test for "done." Translates Karpathy's fourth principle into a concrete workflow.

**Trigger:** Any task with more than one step, or any task where "done" isn't trivially visible.

## The Rule

Before acting, write down what *verifiable output* proves the task is done. If you can't name it, you can't finish the task — go back to `clarify-before-coding`.

## Success-Criteria Format

At the top of your task, declare:

```
Goal: <one sentence>
Done when:
  - [ ] <observable, checkable condition>
  - [ ] <observable, checkable condition>
  - [ ] <observable, checkable condition>
Verification commands:
  - <shell command or check that proves each condition>
```

Every `Done when` item must be something a command, test, or file-read can confirm. Not "it works." Not "it looks right."

## Task Translations

| Imperative ask | Verifiable goal |
|---|---|
| "Add validation" | Failing tests exist for invalid inputs; they pass after the change. |
| "Fix the bug" | A test reproduces the bug and fails; after fix, it passes. |
| "Refactor X" | Full test suite passes before AND after; no behavior change in outputs. |
| "Make it fast" | Before/after benchmark with numbers; target stated upfront. |
| "Clean up the file" | Specific, named issues listed before editing; each crossed off. |
| "Deploy it" | URL returns 200; health check green; rollback plan named. |

## The Loop

```
1. Write Done-when list.
2. Write the verification commands (before coding).
3. Implement.
4. Run every verification command.
5. For each failing check: iterate. Do not proceed.
6. When every check passes: declare done and paste the output.
```

**Do not claim completion without pasting or citing the verification output.** See also `superpowers:verification-before-completion` — this skill is the planning half, that one is the enforcement half.

## Anti-Patterns

- "I think this works" → no. Run the check.
- "The code looks right" → no. Run the check.
- "The types compile" → that's one check, not *the* check.
- Declaring done when only some criteria pass.
- Writing verification commands *after* implementation (you'll unconsciously pick commands that pass).

## When Goals Can't Be Automated

For UI, prose, or design tasks where no command proves success: write the check as a **specific observable** ("button renders in top-right, 40px from edge, opens dialog on click") and verify manually against it. Vague goals like "looks good" are forbidden.

## Success Check

A different agent, handed your Done-when list and verification commands, could finish the task without asking you what "done" means.
