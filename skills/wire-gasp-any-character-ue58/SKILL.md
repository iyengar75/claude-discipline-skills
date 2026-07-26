---
name: wire-gasp-any-character-ue58
description: Wire Unreal Engine 5.8 Game Animation Sample Project (GASP) motion-matching locomotion into MetaHumans, modular characters, and imported skeletal characters while preserving the native GASP pawn. Use for A/T-poses, sliding characters, mannequin replacement, visual overrides, missing IK-retarget dependencies, UE 5.7-to-5.8 retarget migration, Story Framework player integration, or repeatable runtime locomotion proof.
---

# Wire GASP to any character in UE 5.8

Use this architecture:

`native GASP pawn → hidden, ticking SKM_UEFN_Mannequin → IK Retargeter → visible target body → leader-pose followers`

Never equate pawn displacement, compilation, or a component assignment with successful retargeting.
Require changing target bones under real movement input.

## Freeze a proven state

Once source and target bone motion passes:

1. Record SHA-256 hashes for the AnimBlueprint, target IK rig, retargeters, and implementation source.
2. Create recoverable `.proven-working` copies before any further animation experiment.
3. Treat those assets as immutable release inputs.
4. Test warning cleanup, graph migration, and alternative characters on duplicated assets only.
5. Roll back immediately if target bones become constant, even when compilation and displacement
   still pass.

## Read before mutation

Read [portable-manifest.yaml](references/portable-manifest.yaml). For a MetaHuman or modular target,
also read [metahuman-protocol.md](references/metahuman-protocol.md). Use
`scripts/audit_gasp_retarget_closure.py` before copying or wiring assets.

## Establish the source

1. Require both projects to declare `EngineAssociation: 5.8`.
2. Keep the native GASP pawn, its AnimBP, movement components, interfaces, databases, GameMode, and
   PlayerController.
3. Identify its authoritative skeletal mesh by class contract or exact component name
   `CharacterMesh0`; do not trust `FindComponentByClass` when several meshes exist.
4. Hide the source with `HiddenInGame=true`, keep `Visible=true`, and set
   `AlwaysTickPoseAndRefreshBones`.
5. Preserve the complete GASP dependency closure and required plugins.

## Establish the target

1. Choose a retargeter whose source rig matches `SKM_UEFN_Mannequin` and whose target rig matches the
   target body skeleton.
2. Copy the complete dependency closure. A retargeter package existing on disk is insufficient.
   For UE 5.8 MetaHumans, both `RTG_UEFN_to_Metahuman_*` packages require
   `/Game/MetaHumans/Common/Common/Rigs/IK_Metahuman_Retarget`.
3. Treat any `LoadErrors` report naming a missing rig/package as a hard failure. Do not continue to
   runtime wiring.
4. Put the exact tag-map key at component tag index `0` when using Epic's
   `ABP_GenericRetarget`; it consumes the first tag.
5. Prefer a target body component owned by the GASP pawn and attached to `CharacterMesh0` before its
   AnimInstance initializes. A generated MetaHuman ChildActor can supply mesh/material assets, but
   its actor boundary must not become an ambiguous retarget source.
6. When deterministic wiring is required, set the live `IKRetargeter` variable explicitly and use
   `CustomSkeletalMeshComponent` with `CharacterMesh0`; otherwise verify the parent mesh readback.
7. Drive face, torso, legs, feet, and clothing from the animated target body with runtime
   `SetLeaderPoseComponent`. Never give every garment a retarget AnimBP.

## Handle the UE 5.7 optional profile path safely

Epic's older `ABP_GenericRetarget` may animate correctly but call a stale
`IKRetarget IKChains Controller`, causing recurring `Accessed None`.

- Preserve the AnimGraph, EventGraph, variables, function signature, and implementation until a
  UE 5.8-equivalent controller graph has been built and independently motion-proven.
- Prefer the untouched UE 5.8 GASP `ABP_GenericRetarget` when it produces correct target motion.
- Treat the controller warning as a bounded migration defect, but never trade working target motion
  for a quiet log.
- Replace the obsolete controller nodes only with the real UE 5.8 controller API and validate on a
  duplicate asset first.

Never delete/recreate, empty, or pass-through `UpdateRetargetProfile`. In the measured UE 5.8 GASP
asset this froze the MetaHuman even though the retarget dependency closure was complete.

## Prove locomotion

Run two clean game/PIE sessions:

1. Confirm the possessed pawn is the intended native GASP pawn in `MOVE_WALKING`.
2. Apply movement through `AddMovementInput` or the real enhanced-input consumer; never set actor
   transforms.
3. Sample source and target `upperarm_l`, `thigh_l`, and `spine_03` at three or more timestamps.
4. Require target rotations to change. A constant target series is an A/reference-pose failure even
   if the actor moves.
5. Compare corresponding source/target component-space rotations with project-tuned tolerances.
   MetaHuman limb offsets may differ; torso tracking should remain close.
6. Sample body/follower distal bones and require effectively zero leader-pose delta.
7. Capture idle, start, locomotion, turn/strafe, and stop frames or video.
8. Require zero bounded `Accessed None`, retarget dependency errors, GPU crashes, and D3D-device
   removals.
9. Repeat and require no component duplication, hash drift, or changed result.

If the target fails, render the native GASP mannequin as a temporary playable fallback instead of
shipping an A-posed character.

## Diagnose in this order

1. Missing dependency closure in `LoadErrors`.
2. Wrong source mesh or target body variant.
3. Wrong retargeter source/target rigs.
4. Retargeter tag not at index `0`.
5. Target body initialized before its source attachment exists.
6. AnimInstance retargeter variable is `None` or overwritten.
7. Source mesh hidden by visibility/tick disable.
8. Clothing independently retargeting instead of leader-posing.
9. Stale UE 5.7 optional profile controller; repair only on a duplicate after motion already passes.

Return a receipt containing engine versions, asset paths and hashes, closure audit, source/target
mesh names, selected rigs/retargeter, component hierarchy, tags, movement displacement, timestamped
bone samples, follower deltas, bounded log counts, screenshots/video, and second-run comparison.
