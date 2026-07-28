---
name: resume-apex-sf2-blendcap-cc3
description: Resume, validate, preview, or extend the Apex_SF_2 BlendCap doctor-motion workflow and its Reallusion CC3_Base_Plus retarget. Use when returning to the first-ten-seconds abdominal-exam mocap, importing the CC3 character or animation into Unreal Engine 5.8, repairing FBX root/skeleton mismatches, producing a preview, or pausing and handing off this work across Codex, ChatGPT Desktop, Claude Desktop, or Cowork.
---

# Resume Apex SF2 BlendCap CC3

Resume from physical assets and logs; do not rerun capture or overwrite the
accepted character package without a new owner request.

## Start

1. Read `references/checkpoint.md`.
2. Read `references/connections.md` before any GitHub or Obsidian action.
3. Reconcile every claimed asset against disk and the latest Blender/Unreal
   logs. Treat a historical log as history, not proof that an asset still
   exists.
4. Run the shared BlendCap preflight. If `ready_for_capture` is false, preserve
   a command plan and report capture/retarget as `UNRUN`.
5. If the destination `.blend` is empty, use
   `scripts/build_cc3_target.py` to import a verified CC3 FBX into a clean
   30-fps, 300-frame scene.
6. Continue the first unfinished owner-requested gate; do not overwrite an
   accepted capture.

## Preserve

- Keep the original BlendCap body, hands, face, root, and combined artifacts.
- Keep the CC3 package at `/Game/RLContent/CC3_Base_Plus` so its internal
  dependencies remain valid.
- Keep the accepted animation at
  `/Game/RLContent/CC3_Base_Plus/Motion/Clinical/AN_AbdExam_Doctor_First10s_CC3`.
- Treat body and finger motion as accepted for preview.
- Treat lower-body contact and face animation as provisional.
- Keep horizontal root motion in-place unless the owner changes the motion
  contract.
- Never commit licensed BlendCap code, model weights, private media, API keys,
  caches, or generated videos to a public repository.
- Preserve the original source video outside Git. Commit only scripts,
  manifests without secrets, QC summaries, workflow notes, and hashes.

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

## Pause and outward sync

1. Stop launching work and notify every visible worker to preserve state.
2. Update a dated memory checkpoint before synchronization.
3. Package this skill for both OpenAI and Claude-compatible clients.
4. Stage only the intended skill, workflow, memory, and package files.
5. Commit and push only after inspecting repository status and remotes.
6. Mirror the pause note through the configured Obsidian REST/MCP connection.
   If the service is unavailable, record that fact; never claim a mirror.
