---
name: repair-sf2-metahuman-dependencies
description: Audit, restore, and validate missing MetaHuman and Echo packages in Apex_SF_2 on Unreal Engine 5.8. Use when logs report missing `/Game/MetaHumans` packages, Echo fails to load, or a MetaHuman dependency closure must be migrated from the matching UE5.8 Game Animation Sample.
---

# Repair SF2 MetaHuman Dependencies

Restore the smallest authoritative dependency closure while preserving exact Unreal package paths.

## Preconditions

1. Read `references/package-closure.md`.
2. Verify both projects use UE5.8:
   - target: `Apex_SF_2`
   - source: `GameAnimationSample`
3. Re-parse the latest target runtime log. Treat the recorded 20-package list as a checkpoint, not an eternal truth.
4. Back up or version any target package that would be replaced.

## Migration

1. Resolve every missing long package name to the matching source asset.
2. Prefer Unreal Editor AssetTools migration so dependencies and metadata remain valid.
3. Preserve each `/Game/...` destination path exactly.
4. Migrate only the missing closure and dependencies selected by Unreal.
5. Never copy arbitrary assets from another engine version.
6. Never overwrite an existing target package merely because names match; compare provenance and inspect references first.

## Validation

1. Rescan dependencies recursively in the target project.
2. Run the MetaHuman roster audit.
3. Rebuild the editor target.
4. Run standalone/headless runtime validation.
5. Require:
   - zero missing-package `LoadErrors`;
   - zero Blueprint `Accessed None` messages;
   - native retarget ready;
   - target bones changing over time;
   - visible MetaHuman/Echo rendering correctly;
   - GASP locomotion still moving the pawn.

If a package still fails, stop at its first missing transitive dependency and extend the closure deliberately. Do not bulk-copy the entire MetaHumans tree.

## Handoff

Record source and target engine versions, migrated package names, hashes where practical, dependency scan output, build/runtime logs, and visual proof status.
