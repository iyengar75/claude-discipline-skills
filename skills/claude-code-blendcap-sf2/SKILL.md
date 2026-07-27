---
name: claude-code-blendcap-sf2
description: Operate BlendCap 1.0.4 from Claude Code CLI to capture, validate, retarget, import, and deploy body, finger, hand, and facial motion into the Apex SF2 Unreal Engine 5.8 educational experience. Use for Claude-driven clinical-examination mocap, headless Blender, MetaHuman animation, Unreal import, or SF2 station deployment.
---

# Claude Code BlendCap SF2

1. Locate the project and read `Apex_SF_2.uproject`, `SKILLS.md`, and
   `../run-blendcap-unreal-mocap/SKILL.md`. Read
   `references/claude-code-runtime.md`.
2. Use file-backed briefs and reports for unattended work. Keep one Executor
   responsible for Blender/Unreal mutation and Git publication.
3. Run the shared preflight and require `ready_for_capture: true`. Do not
   substitute missing licensed weights or accept terms for the owner.
4. Plan first, then process a consented 3–5 second fixture through body and face
   NPZ plus body/hands/face/root/combined BVH.
5. Retarget and bake body/fingers using an explicit map and reference pose.
   Convert the 52 face curves through a verified MetaHuman mapping.
6. Import into `/Game/Apex/Mocap/<System>/<Exam>/` without changing GASP,
   StoryFramework, or MetaHuman Common assets.
7. Preserve the SF2 GASP driver and MetaHuman visual wrapper. Bind accepted
   motion through a station/sequence keyed by the stable clinical case ID.
8. Validate artifacts and downstream playback. Treat Blender and Unreal exit
   codes as diagnostic information, never as the verdict.
9. Require an independent evaluator to inspect package contents, CLI arguments,
   Unreal asset paths, gameplay binding, and runtime evidence before publish.
10. Commit and push only scoped deliverables. Exclude videos, patient data,
    BlendCap code/weights, environments, caches, credentials, and generated
    engine directories.

Use `UNRUN` when a licensed installation, source clip, or visual contact review
is absent. Never convert missing evidence into PASS.
