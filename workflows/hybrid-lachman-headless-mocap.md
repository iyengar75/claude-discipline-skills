# Hybrid Lachman headless mocap

Status: workflow implemented; new isolated fixture and Unreal solve are UNRUN.

1. Normalize the 3840×2160, 30 FPS source and preserve its SHA-256.
2. Produce a temporal mask/crop containing only the supine patient. Verify one
   detected identity for every fixture frame.
3. Run the same representative 3–5 second fixture through BlendCap and Unreal
   MetaHuman Animator.
4. Preserve raw channels and compare identity continuity, angular jerk,
   tested-knee trajectory, pelvis/foot drift, and contacts.
5. Retarget candidates to one canonical skeleton; select regions only after QC.
6. Apply minimal confidence-aware smoothing and deterministic table/contact IK.
7. Repeat the fixture twice, then solve the full clip.
8. Import under `/Game/Apex/Mocap/MSK/Lachman/` and prove load/playback/render.

The 2026-07-28 candidate is rejected: the input contained two people in every
unrotated frame; tested-knee recovery was near-static while a single calf step
was disproportionately large.
