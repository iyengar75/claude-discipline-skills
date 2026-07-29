# Lachman hybrid mocap checkpoint — 2026-07-29

- Source: `C:\Users\lucas\Documents\blender\Media\LachmanTest\lachmanTest.mp4.mp4`
- Source properties: H.264, 3840×2160, CFR 30 FPS, 566 frames.
- Source SHA-256: `c7006aeff799879483c2fc35eb1b0e15f3b23252a3aa6f15b6636f251eede5f7`.
- Previous unrotated solve: 438/438 frames contained two detected people and
  selected the most prominent subject without identity-lock proof.
- Previous corrected knee samples: 53.55° frame 1, 53.82° frame 30, 59.02°
  frame 438; owner review reports the repeated flexion was not recovered.
- Previous maximum right-calf one-frame step: 6.85165°; entire recovered
  right-calf excursion: 15.334°. Reclassify the candidate as `FAIL`.
- UE 5.8 contains scriptable Live Link Hub mono ingest and Blueprint-callable
  MetaHuman Performance processing. Use it as an independent solver candidate.
- Isolated Unreal fixture:
  `hybrid_ue_fixture_20260729/lachman_patient_fixture_150f.mp4`; 1350×720,
  CFR 30 FPS, 150 frames, 5.0 seconds, SHA-256
  `4944d377331d00cad413b0878a206a900044549f0cb17e3668d06fcfcd530dc3`.
- YOLO11m-pose subject gate: exactly one detected person in 150/150 frames;
  zero missing and zero multi-person frames; minimum primary confidence
  0.9652310609817505. Clinician hands/forearms remain as genuine occlusion.
- Scripted Live Link Hub ingest: `PASS`; log emitted `__HARNESS_OK__`.
  Capture Data cold path:
  `/Game/CaptureManager/Imports/MonoVideoIngestDevice_1/lachman_patient_fixture_150f_1/CD_lachman_patient_fixture_150f_1`.
- Unreal MetaHuman Animator body-only solve: `PASS` after five processing
  stages and cold readback. Performance:
  `/Game/Apex/Mocap/MSK/Lachman/MHP_Lachman_Patient_Fixture_20260729_01`;
  6,051,050 bytes; cold load returned `contains_body_data=true`.
- MetaHuman body export: `PASS` for asset creation/readback. Animation:
  `/Game/Apex/Mocap/MSK/Lachman/AS_Lachman_Patient_Kellan_Body_20260729_01`;
  target Kellan body; MetaHuman base skeleton; duration 4.9666667 seconds.
- Structural animation-track enumeration: `UNVERIFIED`. UE 5.8 Python did
  not expose the animation data model through the attempted accessors.
  Do not promote motion quality until a headless proof render and temporal
  smoothness/anatomical review pass.
- Unreal Editor and Live Link Hub were closed after Capture Data readback.
  Every subsequent solve, reload, and export used `UnrealEditor-Cmd.exe`.
