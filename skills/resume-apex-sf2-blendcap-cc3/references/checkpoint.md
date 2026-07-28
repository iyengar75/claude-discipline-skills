# Apex SF2 BlendCap-to-CC3 checkpoint

Updated: 2026-07-28

## Completed

- BlendCap capture covers seconds 0–10 of `Content/Media/AbdExam_2.mp4`.
- Capture contains 300 frames at 30 fps.
- Body, hands, face, root, combined BVH, NPZ, tracking overlay, and diagnostic
  preview artifacts exist.
- Reallusion `CC3_Base_Plus` and 243 dependencies were copied from ApexExams
  into Apex_SF_2 at the same `/Game/RLContent/CC3_Base_Plus` path.
- Blender baked 53 mapped deformation bones, including both five-finger chains,
  onto the CC3 hierarchy.
- Unreal imported the animation onto `CC3_Base_Plus_Skeleton`.
- Unreal content validation accepted the saved animation asset.

## Canonical paths

- Project:
  `C:\Users\lucas\Documents\Unreal Projects\Apex_SF_2`
- Source capture:
  `Saved\Mocap\AbdExam_Doctor_First10s`
- Animated Blender handoff:
  `Saved\Mocap\AbdExam_Doctor_First10s\CC3_Base_Plus_AbdExam_First10s_Animated.blend`
- Baked FBX:
  `Saved\Mocap\AbdExam_Doctor_First10s\AN_AbdExam_Doctor_First10s_CC3.fbx`
- Character:
  `/Game/RLContent/CC3_Base_Plus/CC3_Base_Plus`
- Skeleton:
  `/Game/RLContent/CC3_Base_Plus/CC3_Base_Plus_Skeleton`
- Animation:
  `/Game/RLContent/CC3_Base_Plus/Motion/Clinical/AN_AbdExam_Doctor_First10s_CC3`
- Detailed local handoff:
  `Saved\Mocap\AbdExam_Doctor_First10s\RETARGET_HANDOFF.md`

## Evidence

- Unreal log marker: `APEX_CC3_ANIMATION_IMPORT_OK`
- Unreal content-validation record names the clinical animation asset.
- Animation uasset SHA-256:
  `03266f04e911203ce8ff233876c52d1935b4aaf67a1109879879888be96168cc`
- Baked FBX SHA-256:
  `059ffaade94ad03e2653ed4834d14f935f9118d0eb421a655f31278cb8b5ffde`
- Animated blend SHA-256:
  `b79f0d271e4ab4ef9f2f236687aada61d4503c6f80ea357dde6c61481fa83db7`

## Resume point

The next action must be selected by the owner. Likely gates are:

1. Open and visually inspect the animation on the CC3 character in Unreal.
2. Produce a short Unreal preview render.
3. Author explicit CC3 facial-curve mapping for the provisional face capture.
4. Perform contact/IK correction for the provisional lower body.

Do not claim facial completion or lower-body contact quality from the current
body animation.
