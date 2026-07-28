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
- BlendCap capture is `UNRUN`: preflight reports no private venv and no required
  SAM/YOLO model weights.
- Body, finger, and face retarget are therefore also `UNRUN`.

## Current canonical paths

- Target scene: `C:\Users\lucas\Documents\blender\RL_Blender.blend`
- Empty-scene backup: `C:\Users\lucas\Documents\blender\RL_Blender.empty-backup.blend`
- Character FBX:
  `C:\Users\lucas\Documents\blender\imports\CC3_Base_Plus_1\CC3_Base_Plus.fbx`
- Fixture:
  `C:\Users\lucas\Documents\blender\artifacts\AbdExam_Doctor_First10s\AbdExam_2_first10s_30fps.mp4`
- Plan:
  `C:\Users\lucas\Documents\blender\artifacts\AbdExam_Doctor_First10s\command-plan.json`

## Resume point

1. Install the purchased BlendCap environment and required models only after
   license acceptance.
2. Repeat preflight until `ready_for_capture: true`.
3. Run the recorded 300-frame plan twice and compare metrics.
4. Create an explicit BlendCap-to-CC3 bone map and 52-curve facial map.
5. Bake, validate, and visually review the result before acceptance.
