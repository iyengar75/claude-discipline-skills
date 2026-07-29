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
- Next gate: create a verified single-patient fixture, then produce two
  repeatable BlendCap solves and one scripted Unreal ingest/solve.
