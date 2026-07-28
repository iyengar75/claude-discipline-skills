---
name: resume-apex-sf2-blendcap-cc3
description: Capture, isolate, retarget, validate, resume, or package BlendCap clinical motion onto a Reallusion CC3_Base_Plus character for Blender and Unreal Engine. Use for standing or supine patient/clinician video mocap, examination-table contact, preserving packed RL materials and textures, preventing twisted/deformed retargets, repairing FBX root/skeleton mismatches, or handing work across Codex, Claude Desktop, and Cowork.
---

# Resume Apex SF2 BlendCap CC3

Resume from physical assets and logs; the first-ten-seconds capture and CC3
retarget are complete. Do not rerun them without a new owner request.

## Start

1. Read `references/checkpoint.md`.
2. Read `references/connections.md` before any GitHub or Obsidian action.
3. For a patient lying on a bed or examination table, read
   `references/supine-retarget.md`.
4. Reconcile every claimed asset against disk and the latest Blender/Unreal
   logs. Treat a historical log as history, not proof that an asset still
   exists.
5. Run the shared BlendCap preflight before any new capture. If
   `ready_for_capture` is false, preserve a command plan and report the new
   capture as `UNRUN`.
6. If the destination `.blend` is empty, use
   `scripts/build_cc3_target.py` to import a verified CC3 FBX into a clean
   30-fps, 300-frame scene.
7. Continue the first unfinished owner-requested gate; do not overwrite an
   accepted capture.

## Preserve

- Keep the original BlendCap body, hands, face, root, and combined artifacts.
- Keep the CC3 package at `/Game/RLContent/CC3_Base_Plus` so its internal
  dependencies remain valid.
- Keep the accepted animation at
  `/Game/RLContent/CC3_Base_Plus/Motion/Clinical/AN_AbdExam_Doctor_First10s_CC3`.
- The accepted local handoff is 300 frames at 30 fps with 54 mapped body/hand
  bones, 52 captured face channels, and eight exported CC3 shape-key actions.
- Keep this take in-place: lock `CC_Base_BoneRoot` translation and transfer hip
  rotation only. Monocular BVH translation is camera-relative and must not be
  copied into the CC3 rig as locomotion.
- The source cuts at video frame 237. Frames 234–241 use an inferred pose
  transition; missing post-cut face samples hold briefly, then fade neutral.
- Preserve the body tracking repair report: 48 frames contain inferred body
  data after the cut, so this is a source-faithful preview, not ground-truth
  motion for those frames.
- Never commit licensed BlendCap code, model weights, private media, API keys,
  caches, or generated videos to a public repository.
- Preserve the original source video outside Git. Commit only scripts,
  manifests without secrets, QC summaries, workflow notes, and hashes.
- Audit every RL image before retarget. If real textures resolve from a
  temporary import directory, pack them into a derivative `.blend` and export
  an adjacent texture payload for Unreal. Never accept a material-degraded
  character as the animation target.

## Retarget contract

1. Use the exported CC3 skeletal hierarchy as the target truth.
2. Transfer 300 frames at 30 fps and preserve both five-finger chains.
3. Preserve Unreal's `root -> pelvis` hierarchy. Blender represents `root` as
   the armature object; explicitly key it so UE receives a root track.
4. Import animation-only through the legacy FBX importer when UE 5.8
   Interchange reports “nothing to import.”
5. Bind the import explicitly to `CC3_Base_Plus_Skeleton`.
6. Require a saved `AnimSequence`, a successful content-validation record, and
   visual inspection before declaring a new revision GREEN.
7. Round-trip exported FBX in a clean Blender process. Require one 103-bone
   armature, 15 meshes, finite keys, a 300-frame body action, and eight
   shape-key actions.
8. Preserve the target armature object transforms and scale. Apply a clinical
   placement through the keyed `CC_Base_BoneRoot`, not by rotating the skinned
   armature object or interpolating camera-space translation.
9. Render sampled overhead and lateral frames before promotion. Reject
   T-poses, double supine rotations, stretched bounds, quaternion flips, limb
   swaps, table hovering, or material/image inventory changes.

## Pause and outward sync

1. Stop launching work and notify every visible worker to preserve state.
2. Update a dated memory checkpoint before synchronization.
3. Package this skill for both OpenAI and Claude-compatible clients.
4. Stage only the intended skill, workflow, memory, and package files.
5. Commit and push only after inspecting repository status and remotes.
6. Mirror the pause note through the configured Obsidian REST/MCP connection.
   If the service is unavailable, record that fact; never claim a mirror.
