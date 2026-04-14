# Claude Discipline Skills

Five Claude Code skills that target the failure modes Andrej Karpathy described in [his post on LLM coding pitfalls](https://x.com/karpathy/status/2015883857489522876): wrong silent assumptions, overcomplication, orthogonal edits, and weak success criteria.

One skill is adopted from [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills). The remaining four are companion skills authored to enforce each Karpathy principle with explicit triggers and checklists.

## Skills

| Skill | Karpathy principle | Failure mode it blocks |
|---|---|---|
| [`karpathy-guidelines`](skills/karpathy-guidelines/SKILL.md) | All four, in brief | General |
| [`clarify-before-coding`](skills/clarify-before-coding/SKILL.md) | 1. Think Before Coding | Silently picking one interpretation and running with it |
| [`simplicity-audit`](skills/simplicity-audit/SKILL.md) | 2. Simplicity First | Bloat, premature abstraction, speculative flexibility |
| [`surgical-diffs`](skills/surgical-diffs/SKILL.md) | 3. Surgical Changes | Drive-by refactors, cosmetic churn, touching unrelated code |
| [`goal-driven-loops`](skills/goal-driven-loops/SKILL.md) | 4. Goal-Driven Execution | Declaring "done" without verifiable success criteria |

## Install

```bash
git clone https://github.com/iyengar75/claude-discipline-skills.git
cp -r claude-discipline-skills/skills/* ~/.claude/skills/
```

Restart Claude Code; the harness will auto-discover each `SKILL.md`.

## Why this set

Karpathy's original skill is short and broad by design. The companion skills here add:

- **Explicit triggers** — each skill states *when* it must fire, so the harness surfaces it at the right moment.
- **Checklists** — turn principles into steps the agent can execute and self-audit against.
- **Anti-pattern lists** — name the specific failure shapes to be rejected.
- **Success checks** — let a reviewer (human or agent) verify the skill was actually followed.

These are **discipline skills**, not workflow skills. They don't tell you *how* to build a feature — they constrain *how* you behave while building one.

## Credits

- Karpathy principles: [@karpathy](https://x.com/karpathy/status/2015883857489522876)
- Upstream skill: [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills) (MIT)
- Companion skills: authored for [@iyengar75](https://github.com/iyengar75)'s Claude Code workflow

## License

MIT
