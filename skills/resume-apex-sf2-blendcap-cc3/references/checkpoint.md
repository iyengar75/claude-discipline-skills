# Apex SF2 BlendCap-to-CC3 checkpoint

Updated: 2026-07-28

## Reconciled current state

- Historical Unreal logs prove an animation was imported and validated on
  2026-07-28, but the previously recorded handoff `.blend`, FBX, and `.uasset`
  were absent when reconciled later that day. Do not call them current.
- The source is `C:\Users\lucas\Documents\blender\Media\AbdExam_2.mp4`
  (3840x2160, 60 fps, 104.211 seconds).
- A fresh 10-second, 30-fps/300-frame CFR fixture and dry-run command plan exist
  under `blender\artifacts\AbdExam_Doctor_First10s`.
- `blender\RL_Blender.blend` is populated with the imported CC3 Base Plus:
  one 103-bone armature and 16 scene objects, frames 1–300 at 30 fps.
- The owner authorized the purchased BlendCap installation. Its private venv,
  CUDA stack, and hash-pinned model set passed the add-on smoke test and
  preflight now reports `ready_for_capture: true`.
- The dynamically tracked clinician crop captured all 300 body frames. Body,
  hand, face, root, and combined BVH/NPZ artifacts exist under the capture
  directory.
- Face detection covers 237/300 frames. The remaining frames follow the hard
  source cut and use a documented hold-then-neutral policy.
- The CC3 derivative contains action `AN_AbdExam_Doctor_First10s_CC3`, 54 mapped
  bones, 30 moving finger bones, finite body keys, and eight facial shape-key
  actions. Root motion is intentionally in-place; maximum measured root step is
  below `0.000002` Blender units.
- A 91 MB FBX round-trips headlessly as one 103-bone armature, 15 meshes, a
  300-frame body action, and eight 300-frame shape-key actions.

## Current canonical paths

- Target scene: `C:\Users\lucas\Documents\blender\RL_Blender.blend`
- Empty-scene backup: `C:\Users\lucas\Documents\blender\RL_Blender.empty-backup.blend`
- Character FBX:
  `C:\Users\lucas\Documents\blender\imports\CC3_Base_Plus_1\CC3_Base_Plus.fbx`
- Fixture:
  `C:\Users\lucas\Documents\blender\artifacts\AbdExam_Doctor_First10s\AbdExam_2_first10s_30fps.mp4`
- Plan:
  `C:\Users\lucas\Documents\blender\artifacts\AbdExam_Doctor_First10s\command-plan.json`
- Animated blend:
  `C:\Users\lucas\Documents\blender\artifacts\AbdExam_Doctor_First10s\capture\RL_Blender_AbdExam_First10s_Animated.blend`
- Animated FBX:
  `C:\Users\lucas\Documents\blender\artifacts\AbdExam_Doctor_First10s\capture\RL_Blender_AbdExam_First10s_Animated.fbx`
- QC:
  `C:\Users\lucas\Documents\blender\artifacts\AbdExam_Doctor_First10s\capture\retarget-qc.json`
  and `fbx-roundtrip-qc.json`
- Proof sheet:
  `C:\Users\lucas\Documents\blender\artifacts\AbdExam_Doctor_First10s\capture\proof\cc3_proof_contact_sheet.png`

## Resume point

1. Inspect the proof sheet and QC reports before requesting a recapture.
2. If a cleaner last 2.1 seconds are required, split at frame 237 and capture
   the handwashing shot as a separate take instead of joining camera spaces.
3. Import the validated FBX into the intended Unreal/CC3 destination and bind
   it explicitly to the CC3 skeleton.
