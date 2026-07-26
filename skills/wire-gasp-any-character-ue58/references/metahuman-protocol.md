# UE 5.8 MetaHuman protocol

## Binding architecture

Use the MetaHuman body mesh as the sole retargeted target. Use its generated actor only to discover
the body, face, clothing, groom, binding, material, and post-process assets.

Create or configure the animated body in this order:

1. Create the body component on the GASP pawn.
2. Copy the selected body skeletal mesh and materials.
3. Insert the exact retargeter key at `ComponentTags[0]`.
4. Attach it to `CharacterMesh0`.
5. Register it.
6. Assign `ABP_GenericRetarget`.
7. Assign the exact UEFN-to-body retargeter.
8. Leader-pose modular parts to it.
9. Hide the original generated body and the GASP source renderer.

## Critical closure lesson

The two MetaHuman retargeter packages do not contain their target rig. A project may contain:

- `RTG_UEFN_to_Metahuman_nrw.uasset`
- `RTG_UEFN_to_Metahuman_ovw.uasset`

and still produce a perfect A-pose because this package is absent:

- `IK_Metahuman_Retarget.uasset`

Search runtime logs for `dependent package ... was not available` before changing Blueprint wiring.
Copy from a UE 5.8-resaved GASP sample, compare hashes, restart, and rescan.

## Proven acceptance signature

A successful run shows:

- source and target bones both changing over time;
- close torso agreement (for example `spine_03`);
- plausible body-variant-specific limb offsets;
- real pawn displacement;
- a visibly changing gait frame;
- no missing-package errors.

Actor displacement with constant target bones is a failure.

Do not remove or pass-through `UpdateRetargetProfile` merely to eliminate the legacy controller
warning. A measured UE 5.8 run regressed immediately to constant target bones after that mutation.
Keep the untouched working AnimBlueprint until an exact UE 5.8 graph replacement passes the same
bone harness.
