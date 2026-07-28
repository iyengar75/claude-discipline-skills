# Lachman patient BlendCap-to-CC3 checkpoint — 2026-07-28

The source `Media/LachmanTest/lachmanTest.mp4` is 3840×2160 at 30 fps. A hard
cut occurs at original frame 128. The accepted capture span is original frames
128–565: 438 frames / 14.6 seconds. The crop was rotated for inference so the
supine patient became upright to the detector. The patient remained the
dominant complete box; the examiner was a partial lower-frame detection.

BlendCap captured 438/438 body frames with zero skips or bbox recoveries.
Repeated 150-frame fixtures were numerically equivalent. Face detection was
438/438 with 52 channels. Separate body, hands, face, root, and combined
artifacts were retained. Feet are clipped by the close source shot and are
model-constrained rather than directly observed.

The realistic `RL_Lachman.blend` references 155 real images from a temporary
Reallusion import directory. They were packed into
`RL_Lachman_Reallusion_Restored.blend`; no real texture was missing. The
original blend remains unchanged.

Two retarget failures were caught and rejected by proof renders: `frame0` BVH
rest erased the absolute clinical posture, and rotating the skinned armature
object produced hierarchy-space deformation. The accepted method uses
canonical T-pose BVH, rotation-only root/hips, and a measured constant table
alignment baked into `CC_Base_BoneRoot`. The imported armature object remains
at its original `0.01` scale.

The review candidate contains 54 mapped bones, 438 frames at 30 fps, finite
keys, 100% face coverage, 155 packed character images, 15 character meshes, and
six separate examination-table meshes. Maximum sampled required-bone step is
about 3.2 degrees/frame. An Unreal FBX round-trip produces one 103-bone
armature, 21 meshes, six facial actions, and the same 438-frame duration
(reported as frames 2–439 after Blender FBX import). An adjacent 154-file
texture directory is included because FBX embedding is not trusted.

The candidate is open in Blender for owner review. Do not replace
`RL_Lachman.blend` until that visual review is accepted. Treat this monocular
Lachman animation as educational visualization, not diagnostic laxity data.
