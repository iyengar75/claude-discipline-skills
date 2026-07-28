# Lachman patient BlendCap-to-CC3 checkpoint — 2026-07-28

The source `Media/LachmanTest/lachmanTest.mp4` is 3840×2160 at 30 fps. A hard
cut occurs at original frame 128. The accepted capture span is original frames
128–565: 438 frames / 14.6 seconds. The accepted solve uses the unrotated
post-cut crop. The patient remained the dominant complete box; the examiner was
a partial detection.

BlendCap captured 438/438 body frames with zero skips or bbox recoveries.
An unrotated 60-frame fixture produced the first correct supine Blender proof.
Face detection was nominally 438/438 with 52 channels, but the face was too
small for reliable expression fidelity; the accepted CC3 take keeps the face
neutral while preserving the face NPZ for audit. Separate body, hands, face,
root, and combined artifacts were retained. Feet are clipped by the close
source shot and are model-constrained rather than directly observed.

The realistic `RL_Lachman.blend` references 155 real images from a temporary
Reallusion import directory. They were packed into
`RL_Lachman_Reallusion_Restored.blend`; no real texture was missing. The
original blend remains unchanged.

Several retarget failures were caught and rejected by proof renders: `frame0`
BVH rest erased the absolute clinical posture; the rotated inference proxy
produced a side-rolled, raised-arm reconstruction; and rotating the skinned
armature object caused hierarchy-space deformation. The accepted method uses
the unrotated crop, canonical T-pose BVH, rotation-only root/hips, and a measured
constant table alignment baked into `CC_Base_BoneRoot`. The imported armature
object remains at its original `0.01` scale.

The accepted review candidate contains 54 mapped bones, 438 frames at 30 fps,
finite keys, a neutral face, 155 packed character images, 15 character meshes,
and six separate examination-table meshes. Maximum sampled required-bone step
is about 6.86 degrees/frame. It remains supine with a flexed tested knee and
sampled mattress penetration below 1 mm. An Unreal FBX round-trip produces one
103-bone armature, 21 meshes, finite body/static-neutral facial actions, and the
same 438-frame duration (reported as frames 2–439 after Blender FBX import).
An adjacent 154-file texture directory is included because FBX embedding is not
trusted.

The unrotated full-span candidate is open in Blender for owner review. The exact
original is preserved as `RL_Lachman.original-backup.blend`. Treat this
monocular Lachman animation as educational visualization, not diagnostic laxity
data.
