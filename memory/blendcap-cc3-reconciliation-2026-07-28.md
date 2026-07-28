# BlendCap CC3 reconciliation — 2026-07-28

The Blender workspace was re-audited before capture. `RL_Blender.blend` was
empty, while `imports/CC3_Base_Plus_1/CC3_Base_Plus.fbx` contained the actual
103-bone CC3+ target and extensive facial shape keys. The target blend was
backed up and repopulated headlessly.

The first 10 seconds of `AbdExam_2.mp4` were normalized to 30 fps (300 frames)
and a BlendCap command plan was generated. Capture is `UNRUN` because the
installed BlendCap extension lacks its private venv and required SAM/YOLO
weights. No licensed package, model, source media, token, or generated video is
stored in this repository.

Historical Unreal logs show a prior successful import, but the corresponding
handoff blend, FBX, and uasset were absent during reconciliation. Logs are not
substitutes for current artifact existence.

Resume by installing the licensed dependencies with owner acceptance, repeating
preflight, running the fixture twice, then authoring and validating explicit CC3
body/finger and facial mappings.
