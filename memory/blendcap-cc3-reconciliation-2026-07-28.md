# BlendCap CC3 reconciliation — 2026-07-28

The Blender workspace was re-audited before capture. `RL_Blender.blend` was
empty, while `imports/CC3_Base_Plus_1/CC3_Base_Plus.fbx` contained the actual
103-bone CC3+ target and extensive facial shape keys. The target blend was
backed up and repopulated headlessly.

The owner authorized the purchased BlendCap installer. Its private environment,
CUDA dependencies, hash-pinned models, smoke test, and capture preflight all
passed. A dynamic crop isolated the clinician across the source cut; the
300-frame body capture completed with no skipped frames, the facial solve
detected 237 frames, and body/hand/face/root/combined artifacts were exported.

The capture was retargeted headlessly to the 103-bone Reallusion CC3+ rig using
54 explicit body/finger mappings and a 52-channel MediaPipe-to-Reallusion face
map. Because monocular BVH root translation reflected camera-space drift, the
accepted take is in-place and hip translation is not duplicated. The source
cuts at frame 237; frames 234–241 are an inferred pose bridge, and missing
post-cut face samples hold briefly before fading neutral.

The derivative blend validates at 30 fps over frames 1–300 with finite keys,
30 moving finger bones, eight facial shape-key actions, and maximum root step
below 0.000002 Blender units. Its FBX round-trip contains one animated 103-bone
armature, 15 meshes, and eight facial actions. Eight headless proof frames and a
contact sheet were generated. Licensed code, weights, private media, tokens,
and generated binary artifacts remain outside this repository.
