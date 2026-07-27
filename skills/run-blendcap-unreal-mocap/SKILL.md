---
name: run-blendcap-unreal-mocap
description: Preflight, capture, validate, and hand off markerless clinical-examination motion from BlendCap 1.0.4 through headless Blender to Unreal Engine 5.8. Use for video-to-motion work involving body, hands/fingers, face, BVH/FBX export, MetaHuman retargeting, reproducible batch capture, or diagnosing a BlendCap workstation.
---

# Run BlendCap Unreal MoCap

1. Read `references/pipeline-contract.md`. Read
   `references/sf2-integration.md` when the destination is Apex SF2.
2. Run the non-mutating preflight before installing or capturing:

   ```bash
   python scripts/blendcap_pipeline.py preflight \
     --addon-root /absolute/path/to/BlendCap_v1.0.4 \
     --blender /absolute/path/to/blender
   ```

3. Treat a missing `venv` or required model as a hard gate. Run BlendCap's
   purchased installer only after the owner accepts the bundled third-party
   licenses. Never commit or redistribute its weights, environment, or package.
4. Normalize each source to a constant frame rate. Use a locked frame span for
   every channel. Capture body before face so face cropping can reuse body
   tracking.
5. Preview a 3–5 second representative interval before a full solve. Require one
   subject, unobstructed joints, visible hands, and a face large enough for
   stable landmarks.
6. Generate a command manifest without running it:

   ```bash
   python scripts/blendcap_pipeline.py plan \
     --addon-root /absolute/path/to/BlendCap_v1.0.4 \
     --video /absolute/path/to/clip.mp4 \
     --output-dir /absolute/path/to/output \
     --fps 30 --start-frame 0 --max-frames 150
   ```

7. Preserve separate artifacts for body, hands/fingers, face, and root even when
   producing a combined BVH. Do not claim MetaHuman facial compatibility merely
   because a combined BVH imports.
8. Retarget and bake body motion in Blender or Unreal against a verified
   skeleton map. BlendCap ships no Unreal/MetaHuman retarget preset. Validate
   every bone mapping, reference pose, scale, root axis, and finger chain.
9. Route facial data separately: retain the face NPZ (52 MediaPipe
   blendshapes, landmarks, gaze, and head transform), then implement and verify
   an explicit curve/bone mapping for the target face rig.
10. Import into Unreal headlessly only after the FBX/BVH passes finite-value,
    FPS, frame-count, joint-completeness, root-jump, foot-slide, finger-excursion,
    and face-detection checks.
11. Validate in a disposable Unreal destination first. In SF2, preserve the
    hidden GASP animation driver and the MetaHuman visual wrapper; import the
    clinical animation as an asset, not as a replacement locomotion graph.
12. Record input hash, exact arguments, tool versions, model hashes, output
    hashes, and QC results. A batch is complete only when the same short fixture
    produces equivalent metrics twice.

Use `--help` on the bundled BlendCap CLIs for version-specific flags. Never put
API keys, tokens, patient identifiers, or licensed model files in logs or Git.
