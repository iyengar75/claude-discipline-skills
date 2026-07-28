# BlendCap supine CC3-to-Unreal workflow

1. Preserve and hash the owner `.blend`.
2. Audit and pack every resolvable Reallusion image into a derivative.
3. Detect camera cuts and create an identity-locked patient crop.
4. Rotate the inference proxy when needed; never merge unrelated camera
   coordinate systems.
5. Repeat a 3–5 second body fixture and compare finite rotation/coordinate
   metrics.
6. Capture one locked frame span for body, hands, and face.
7. Export separate NPZ/BVH channels using canonical T-pose rest and no foot
   locking for supine motion.
8. Retarget 54 explicit CC3 body/finger bones with rotation-only root/hips.
9. Bake measured table alignment through `CC_Base_BoneRoot`.
10. Create the examination table separately and validate contact.
11. Preserve all RL material, image, mesh, shape-key, and armature inventories.
12. Render overhead/lateral proof frames and inspect the derivative in Blender.
13. Export FBX plus adjacent textures; round-trip the skeleton, meshes, body
    take, and facial actions in a clean process.
14. Promote the derivative only after owner visual approval.
15. Commit only reusable scripts/docs/QC metadata. Never commit licensed
    weights, private video, character binaries, or textures.
