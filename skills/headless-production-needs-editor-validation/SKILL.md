---
name: headless-production-needs-editor-validation
description: Headless Unreal/Blender production is not self-certifying — a headless gate that checks exit codes, file sizes, or a "success: true" return is structurally blind and will pass an empty artifact. Use this skill whenever you run Blender or Unreal headlessly (commandlets, --background, -run=pythonscript, HighResShot, batch retarget, render farms), whenever you write or trust an automated QC/acceptance gate for generated content, whenever someone reports that a pipeline "passed" but the output looks wrong, and whenever you are about to declare a generated asset done without having opened it. Also use it when deciding who certifies work — the agent that built a thing cannot be the agent that clears it.
---

# Headless production needs editor validation

Headless is how you *produce*. It is not how you *verify*. The gap between those two is where
weeks disappear, because a headless pipeline fails silently and cheerfully: it returns 0, writes
a plausibly-sized file, logs "Saved", and hands you nothing.

Every rule below was paid for. The cost is in the parentheses.

## The gate must observe the thing, not a proxy for the thing

A proxy is any signal that correlates with success without being success. Each of these was
trusted and each was wrong:

| Proxy trusted | What it actually proved | Reality |
|---|---|---|
| process exit code 0 | the process ended | Blender exits **0 after a traceback** |
| PNG is 230 KB | bytes were written | the frame was **completely blank** |
| `save_current_level()` returned True | the call ran | saves **silently no-op** |
| actor label appears in the `.umap` bytes | a string is in a file | not a **loadable actor** |
| per-frame rotation magnitude | something moved | a knee bending **backwards** scored 89.6° |

The repair is always the same shape: **load the artifact back and inspect its content.** Read the
image pixels and require variance. Cold-reload the level in a *fresh process* and count actors.
Re-parse the saved file and compare against what you commanded. If your check would still pass
when the output is empty, it is not a check.

## Acceptance for any headless step: three legs, not one

1. **A sentinel printed as the very last statement**, after all work — a traceback can never
   produce it.
2. **A non-empty QC file** written in a `finally:` block, so a crash still leaves a record.
3. **An explicit `status == "PASS"`** computed from checks that inspected content.

Missing any leg, the step did not pass. The exit code is not a fourth leg; it is not evidence at all.

## Every gate needs a fixture it must REJECT

A gate that cannot fail is not a gate — it is a rubber stamp with extra steps. Keep a **negative
control** in the permanent fixture set: for animation, a clip containing *zero* motion; for
rendering, a scene with the subject removed. Assert that the gate **fails** it.

(A per-frame magnitude gate certified a motionless clip AND a backwards-bending knee as PASS.
Every historical "PASS" from that gate was uninformative — not necessarily wrong, but carrying
no evidence either way. Finding this cost one 2-second synthetic clip; not finding it had already
cost a week.)

## Open the editor. Actually look.

After the headless run passes all three legs, **open Blender or the Unreal editor on the result
and look at it.** This is not ceremony. A blank render, a figure cropped out of frame, a character
in T-pose, a level whose actors loaded but whose animation is not playing — all of these pass
well-written content checks and are obvious in one second of human or visual inspection.

Budget for it: headless produces, the editor certifies. If you are about to say "done" and you
have not seen the thing, you are reporting a proxy.

## The builder cannot certify the build

Separate the agent that produces from the agent that judges, and give the judge the authority to
reject. Self-review fails in a specific way: you check the thing that was easy to measure rather
than the thing that mattered, because you already believe it works.

(Three consecutive fixes were rejected by an independent evaluator. Each rejection found a
different class of error the author could not see: reading magnitude while ignoring direction;
a self-check that modelled the *wrong defect* and therefore passed while the rig failed; and an
acceptance criterion that was unachievable by construction. The author had written all three and
believed all three.)

When you receive a rejection, the useful response is to ask what the evaluator could see that you
could not — the answer generalizes. When you *issue* a task, state the acceptance numbers up front
and add "reject if any misses", so relaxing the threshold to fit the result is visibly off-limits.

## Two-point reasoning about a continuous curve

If a value is a function of time, agreement at the endpoints tells you nothing about the interior.
Sample between them.

(An absolute error of 0.014° at the endpoint looked like proof of correctness. Interior sampling
showed the error was **11.223° at rest**, decaying monotonically — the endpoints were simply where
the curve crossed. A defect was nearly closed on two data points.)

## Practical traps that cost real hours

- **Paths through Windows tooling**: `\u`, `\t`, `\n` in a path get read as escapes. `_ORCH\demo\ue_build.py`
  resolves to `demo_build.py`. Use forward slashes, or don't start a filename with `u`/`t`/`n`.
- **Camera clip planes**: Blender's default `clip_end` is 100. Auto-framing a subject 300 units away
  renders a blank frame with no warning.
- **API signatures drift between engine versions.** Set properties defensively by trying candidate
  names rather than asserting a keyword signature you have not introspected.
- **A BVH import has no skin.** Bones alone render nothing; bone-parent simple geometry if you need
  a visual.
- **Derive Windows paths explicitly** (`wslpath -w -a`) when calling Windows binaries from WSL.

## The shape to reach for

    headless produce  ->  three-leg acceptance  ->  content-inspecting checks
                                                  + a negative control that must FAIL
                                                  -> OPEN THE EDITOR AND LOOK
                                                  -> independent evaluator certifies

Anything you skip in that chain, you are trusting a proxy. Name which proxy, out loud, so the
person reading your report knows what was actually established.
