---
name: surgical-diffs
description: Keeps edits minimal and traceable. Use when modifying existing files to prevent drive-by refactors, cosmetic churn, comment rewrites, and unrelated "improvements" that balloon diffs and hide intent.
license: MIT
---

# Surgical Diffs

Counters the failure mode Karpathy named: *"they still sometimes change/remove comments and code they don't sufficiently understand as side effects, even if orthogonal to the task."*

**Trigger:** Any edit to an existing file. Especially when you notice code nearby that you think could be "cleaner."

## The Rule

**Every changed line must trace directly to the user's request.** If you cannot point at the user's words and explain why a line had to change, revert it.

## What You May Touch

- Lines that implement the requested change.
- Imports, variables, or helpers that *your* change made newly unused — delete them.
- A single line immediately adjacent only when the change would be syntactically invalid otherwise.

## What You May NOT Touch

- Formatting, whitespace, or style in unrelated regions — even if inconsistent.
- Comments that describe code you didn't change.
- Variable or function renames for "clarity" when the old name works.
- Type annotations that weren't asked for.
- Pre-existing dead code — mention it in your reply, don't delete it.
- Unrelated bugs you notice — mention them, don't fix them in this diff.
- `import` reordering, trailing commas, quote style, line length re-wrapping.

## Self-Audit Before Saving

Before writing the file, mentally run:

```
For each changed hunk:
  1. Which sentence in the user's request caused this hunk?
  2. If I cannot answer (1), revert the hunk.
  3. Is there a smaller edit that achieves the same result? If yes, use it.
```

## The "Mention, Don't Touch" List

When you see something off-task, log it in your reply under a short `## Noticed (not fixed)` section. Let the user decide.

## Anti-Patterns

- "While I was in there, I also…" — No. Stop.
- "Modernized the imports" — No.
- Rewriting a comment because the new code "deserves a better explanation" — No, unless the comment is now wrong.
- Converting `var` to `let`, `function` to arrow, tabs to spaces — No.

## Success Check

The diff reviewer should be able to read every changed line and say *"yes, that directly serves the stated request."* If any line forces them to think *"why is this here?"* — the skill failed.
