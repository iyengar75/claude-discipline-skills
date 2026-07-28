# Supine clinical retarget

1. Split hard camera cuts into independent solves. For identity isolation,
   prefer the shot where the patient is the only complete dominant person.
2. Prefer an unrotated supine crop whenever the detector can maintain the
   patient track. Rotating the proxy can make the 3D solver reconstruct an
   upright person and produce a side-rolled, twisted retarget even when 2D
   identity tracking improves. If rotation is unavoidable, treat it as a
   fixture experiment and reject it unless the Blender proof remains supine.
3. Export BVH with `--rest-pose tpose` when absolute clinical posture must be
   preserved. `frame0` makes the first captured posture the neutral rest pose
   and can erase the visible examination setup.
4. Disable foot locking for a supine patient. Feet are not floor contacts.
5. Map `Root` and `Hips` rotation only. Discard camera-relative locomotion.
6. Derive the table-alignment rotation from the animated head-to-feet axis.
   Bake the constant correction into `CC_Base_BoneRoot` across the take.
   Preserve the armature object's imported rotation and `0.01` scale.
7. Place the pelvis center approximately one posterior-body thickness above
   the mattress, then verify head/pillow, scapula, sacrum, heel, and tested-leg
   contact visually. Do not use an outboard hand as the global contact minimum.
8. Preserve character meshes, shape keys, materials, and images exactly. Add
   the table as separate geometry.
9. Reject any candidate until overhead and lateral samples show the body lying
   on the table without twisting. Open the derivative in Blender for timeline
   review before replacing the named owner file.
10. If the face is small or the refine report marks it unreliable, preserve the
    52-channel NPZ for audit but clear facial animation and keep the RL face
    neutral. Nominal per-frame detection is not sufficient evidence.
11. Export the character, table, animation, and adjacent textures. Round-trip
    in a blank Blender process and report FBX's common `1..N` to `2..N+1`
    frame offset without confusing it with a duration error.

Treat monocular Lachman motion as educational visualization, not a diagnostic
measurement of ligament laxity.
