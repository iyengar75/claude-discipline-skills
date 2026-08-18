---
name: nvidia-motion-generation-ardy-motionbricks
description: NVIDIA's two 2026 motion-generation releases — ARDY and MotionBricks — what each one actually is, which to reach for, and the traps in getting their output onto a MetaHuman or Reallusion CC character. Use this whenever the task involves text-to-motion, AI-generated animation, replacing failed video motion capture, ARDY, MotionBricks, GR00T Whole-Body Control, BONES-SEED, or "smart objects"/"smart locomotion". Also use it when someone cites a video or article claiming one tool does what the other does — the two are routinely conflated, including by coverage that names the wrong repo.
---

# ARDY and MotionBricks — two different papers, routinely conflated

> **Vendor facts — verified 2026-08-18 against the primary sources. Re-verify before relying.**
> - **ARDY** — `github.com/nv-tlabs/ardy` · SIGGRAPH 2026 · *Autoregressive Diffusion with Hybrid
>   Representation for Interactive Human Motion Generation* · **Apache-2.0** code, checkpoints
>   under **NVIDIA Open Model License** (research + commercial, with attribution)
> - **MotionBricks** — `github.com/NVlabs/GR00T-WholeBodyControl`, `motionbricks/` subdir ·
>   project page `nvlabs.github.io/motionbricks/` · **dual license: Apache-2.0 source +
>   NVIDIA Open Model License weights** — GitHub reports `NOASSERTION` because its parser
>   cannot read a dual-license file; that is NOT a restriction
>   *(measured: 3,361 stars, last push 2026-08-13)*
> - MotionBricks preview released 2026-04-27 — interactive G1 demo, synthetic training pipeline,
>   pretrained VQVAE/pose/root checkpoints. Vendor-advertised: 350k+ skills from the BONES-SEED
>   dataset, 15,000 FPS, ~2 ms latency.

**They are different papers with different jobs.** Popular coverage merges them — one widely-shared
video describes MotionBricks' features while linking ARDY's repo. Check which repo you are actually
in before quoting a capability.

| | **ARDY** | **MotionBricks** |
|---|---|---|
| Controls | text **+ kinematic constraints** — waypoints, full-body keyframes, sparse joint positions/rotations | text + **smart primitives**; smart objects = character↔*object* |
| Strength | **precision** — you specify where a joint must be, at which frame | **speed and variety** — zero-shot styles, locomotion |
| Reach for it when | a pose must be anatomically exact (clinical, instructional, safety-critical) | you need lots of natural varied movement cheaply |
| Neither does | **two-character interaction.** No `two-person`/`multi-char`/`partner`/`dyad` modules in either. | |

## Why this replaces video mocap — and what it does not fix

Video mocap jitter is **estimation noise**: a per-frame guess from pixels that wobbles. Text-to-motion
generates from a learned prior, so there is no measurement and nothing to filter. That genuinely
removes jitter.

It does **not** fix the retarget. Both models emit rotations in their own skeleton, and that is where
pipelines actually fail — see the rest-basis trap below.

Some characters do not need either tool. A **passive** subject — someone lying still whose limb is
moved by another person — is a static pose plus commanded joint angles. That is procedural keyframing,
and it is also the case monocular pose estimators handle worst (out-of-distribution posture, occlusion,
no self-motion). Author it; don't capture it.

## The trap that will bite you: rest basis

ARDY ships its skeletons' rest pose as data, and they are nowhere near Unreal's convention:

    cskel29 ("Core")   root rest =  90.00 deg about -X   | 17 of 29 joints non-identity
    somaskel77 (SOMA)  root rest = 119.89 deg about [0.577,0.577,0.577] | 48 of 77

Copying a bone's local rotation onto a target whose rest basis differs — with no change of
coordinates — is correct only when the bases coincide and anatomically impossible otherwise.
Measured consequence on a real rig: a knee delivering a magnitude of 89.596 deg with **162.897 deg of
DIRECTION error** (a backwards knee), which a magnitude-only gate passed.

**Before trusting any generated motion, measure the source rest basis and gate the delivered
result on magnitude AND direction.** See `headless-production-needs-editor-validation`.

## Practical notes

- **ARDY ships no FBX/BVH/USD exporter.** `ardy/skeleton/bvh.py` is a PARSER for training data —
  it has no write path. Budget for building `.npz -> BVH` yourself; the `.npz` carries
  `posed_joints` plus local/global joint rotations.
- **VRAM**: ARDY's fast path wants ~14 GB for a Llama-3-8B text encoder (tested on RTX 4090).
  On 8 GB, put the encoder on CPU (`cpu/bfloat16`) or precompute embeddings — text encoding is
  once per prompt, not per frame, so a fixed prompt library makes this a non-issue.
- **Blackwell (RTX 50-series, sm_120)**: stock cu121 wheels fail at RUNTIME, not install.
  Use a cu130 build; `torch.cuda.get_arch_list()` must contain `sm_120`.
- Neither is a drag-and-drop Unreal plugin. Both are research pipelines: Python, checkpoints, setup.

## Sequencing that avoids wasted work

Install the generator LAST. Fix and gate the retarget first, because every generator — and all five
video-mocap tools before them — feeds the same stage. Adopting a new model on an unguarded pipeline
produces one more indistinguishable failure, weeks later.

    fix + gate retarget  ->  build the exporter  ->  THEN generate
