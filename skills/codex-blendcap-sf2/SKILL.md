---
name: codex-blendcap-sf2
description: Operate BlendCap 1.0.4 from the Codex CLI to capture, validate, retarget, import, and deploy body, finger, hand, and facial motion into the Apex SF2 Unreal Engine 5.8 educational experience. Use for Codex-driven clinical-examination mocap, headless Blender, MetaHuman animation, Unreal import, or SF2 station deployment.
---

# Codex BlendCap SF2

1. Locate the project and read `Apex_SF_2.uproject`, `SKILLS.md`, and
   `../run-blendcap-unreal-mocap/SKILL.md`. Read `references/codex-runtime.md`.
2. Keep BlendCap inference, Blender retarget/bake, Unreal import, and SF2
   gameplay validation as separate artifact-gated stages.
3. Run the shared preflight. Stop capture when its JSON reports
   `ready_for_capture: false`; do not invent or silently download licensed
   weights.
4. Generate and inspect a command plan before running inference. Use a
   consented, de-identified 3–5 second fixture first.
5. Preserve body NPZ, face NPZ, split BVHs, combined BVH, baked FBX, command
   manifest, hashes, QC report, and Unreal import report.
6. Retarget body and fingers against a verified skeleton map. Map the 52 face
   curves explicitly to MetaHuman controls; a combined BVH is not RigLogic
   proof.
7. Import into `/Game/Apex/Mocap/<System>/<Exam>/`. Never overwrite GASP,
   StoryFramework, or MetaHuman Common assets.
8. Preserve `BP_SF2_GASP_MetaHuman`, hidden ticking `CharacterMesh0`,
   `ABP_GenericRetarget`, and the matching MetaHuman retargeter.
9. Bind accepted examination animations to a station interaction or clinical
   sequence keyed by the stable case ID. Keep curriculum, QBank, and Lovable
   references behind that ID contract.
10. Run the existing SF2 headless validator and add motion-specific checks.
    Gate on fresh artifacts, expected bytes, loadability, frame/FPS parity,
    finite transforms, finger motion, face coverage, root continuity, and
    downstream playback—not exit code.
11. Commit only intended text/scripts and generated Unreal assets. Never commit
    source patient video, BlendCap packages, model weights, caches, tokens, or
    DerivedDataCache.

Use the evaluator/executor pattern for unattended batches. Report `UNRUN`
instead of fabricating a pass when installation, source media, or visual
contact review is unavailable.
