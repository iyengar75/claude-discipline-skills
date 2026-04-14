---
name: simplicity-audit
description: Forces a "200-to-50 lines" self-audit before finalizing code. Use whenever you're about to deliver implementation code, especially if it introduces new abstractions, config options, or error-handling branches. Blocks the overcomplication failure mode.
license: MIT
---

# Simplicity Audit

Counters the failure mode Karpathy named: *"they really like to overcomplicate code and APIs, bloat abstractions… implement a bloated construction over 1000 lines when 100 would do."*

**Trigger:** Before finalizing any implementation. Non-negotiable when you've written a class, factory, base class, config schema, or more than ~100 lines of new code.

## The Audit (run mentally, in order)

1. **Senior engineer test.** Would an experienced engineer look at this and say *"this is more than the problem needs"*? If yes → simplify.

2. **Line-count test.** Could a competent engineer solve the same problem in ≤ 25% of the lines? If yes → rewrite.

3. **Abstraction test.** For every class, interface, base class, registry, factory, strategy, or hook: does it have **at least two real callers today**? If not → inline it.

4. **Config test.** For every option, flag, or parameter: did the user ask for it? If not → remove it, hard-code the default.

5. **Error-handling test.** For every `try`/`except`, `if err != nil`, `.catch`, or validation check: does this failure mode actually occur at this layer? If it's defensive padding for impossible cases → remove it.

6. **Speculation test.** Grep your own code for "in case", "future", "extensible", "pluggable", "flexible", "generic". Every hit is a simplification candidate.

## Hard Rules

- **No abstractions for single-use code.** One caller = inline.
- **No error handling for impossible scenarios.** Trust internal invariants; validate only at system boundaries.
- **No configurability the user didn't ask for.** Hard-code it.
- **No premature parameterization.** Literals are fine until a second caller needs a different value.
- **No "framework" when a function works.** No "engine" when a script works.
- **Three similar lines is better than a premature abstraction.** DRY is a heuristic, not a law.

## When Complexity IS Justified

Keep complexity only when one of these is true, and state which when delivering:
- It exists in the user's explicit requirements.
- It exists in the codebase's existing patterns and you're matching style (see `surgical-diffs`).
- It's at a real system boundary (external API, user input, I/O).
- Removing it would require duplicating a non-trivial algorithm more than twice.

## Delivery Format

When you finish, state one line: *"Simplicity audit: passed — [why]."* Or: *"Considered [abstraction/feature] and rejected because [reason]."*

## Success Check

A reviewer should not be able to delete any line, parameter, class, or branch and still have the code solve the stated problem. If they can — you failed the audit.
