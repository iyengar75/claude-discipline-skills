---
name: orchestrate-hybrid-clinical-mocap
description: Orchestrate reproducible headless clinical-examination motion capture using BlendCap, Blender, Unreal Engine 5.8 Capture Manager/MetaHuman Animator, and artifact-based QC. Use for supine or contact-rich maneuvers such as Lachman testing, mono-video subject isolation, jitter diagnosis, channel comparison or fusion, MetaHuman retargeting, Live Link Hub scripted ingest, and unattended evaluator/executor runs.
---

# Orchestrate Hybrid Clinical MoCap

1. Read `references/pipeline.md`. Read `references/connections.md` on a new
   computer or before publication.
2. Run `scripts/hybrid_mocap_preflight.py`. Stop on a missing required
   dependency. An open UI is not readiness evidence.
3. Record source hash, consent/privacy state, role, contacts, target skeleton
   and MetaHuman, frame span, FPS, root policy, and thresholds.
4. Normalize once to CFR. Crop or mask one performer without altering timing or
   frame count. Keep source media outside Git.
5. Run the identical 3–5 second fixture through two independent paths:
   BlendCap body/hands/face and UE 5.8 Capture Manager/MetaHuman Animator.
6. Treat ingest and solve as separate gates. Preserve raw artifacts.
7. Compare finite values, frame/FPS parity, identity continuity, root
   acceleration, angular velocity/jerk, knee trajectory, contact drift, hand
   excursion, and face coverage before filtering.
8. Retarget accepted candidates to a verified common skeleton before selecting
   or blending regions. Never average unrelated raw rotations or drive one
   skeleton from both solvers live.
9. Smooth only after outlier diagnosis. Use confidence-aware interpolation,
   minimal zero-phase filtering, joint limits, and table/contact constraints.
10. Derive one supine table basis from shoulders, hips, and head. Apply it at
    the armature/component level, never as injected root-bone pitch.
11. Retarget parent-to-child, then correct pelvis, scapulae, feet, clinician
    hands, and knee contact deterministically. Map face curves separately.
12. Separate executor and evaluator. The executor creates immutable candidates;
    the evaluator emits QC JSON/proof frames and decides `PASS`, `FAIL`, or
    `UNRUN`. Require two equivalent fixture runs.
13. Gate on `__HARNESS_OK__` plus the artifact consumed downstream, never process
    exit code alone. Prove headless ingest, solve, export, import, load, playback,
    and proof render.
14. Import only beneath `/Game/Apex/Mocap/<System>/<Exam>/`. Preserve GASP,
    StoryFramework, MetaHuman Common, hidden `CharacterMesh0`,
    `ABP_GenericRetarget`, and existing retargeters.
15. Commit only skills, scripts, manifests, schemas, and small reports. Exclude
    footage, licensed weights, environments, caches, identifiers, and secrets.

Report the first failed gate and its exact recovery command. Do not silently
fall back to editor clicking.
