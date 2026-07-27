# Apex SF2 UE5.8 Runtime Pause — 2026-07-27

Status: **PAUSED BY OWNER**

The fleet is stopped and should resume from this checkpoint upon the owner's return.

## Fleet state

- Executor/root: checkpointing and publication completed.
- Ohm (`ue58_api_research`): completed.
- Ramanujan (`asset_closure_audit`): completed and stopped.
- Hegel (`migration_test_design`): completed.

## Proven state

- `UApexRetargetAnimInstance` replaces the obsolete runtime IK-chain-controller path.
- Editor build and repeated game validation passed.
- Blueprint `Accessed None` count: 0.
- Native retarget ready count: 1.
- Nine target-bone samples changed.
- Locomotion displacement: approximately 31–32 metres.
- `ABP_GenericRetarget` preserved at SHA-256:
  `7f9f964703c06d2802a228ef9a7906c0fe390e94f9edfb5b4f637a4d18c82978`
- Apex Academy façade and specialty navigation signage implementation is present.

## First task on return

Repair the 20 MetaHuman/Echo missing packages using the matching UE5.8 Game Animation Sample source. Follow `_ORCH/workflows/repair-sf2-metahuman-echo-dependencies.md`. All 20 direct packages were found locally in the authoritative UE5.8 source; migrate through Unreal with exact `/Game` paths, then validate the recursive closure.

## Gates before further refinement

1. Zero missing-package `LoadErrors`.
2. Zero Blueprint `Accessed None`.
3. Native retarget ready and target bones moving.
4. GASP locomotion displacement retained.
5. Fresh visual capture proves MetaHuman/Echo rendering, Apex Academy façade placement, and AAA navigation signs.

The local Unreal project is not a Git worktree. Do not claim its source changes were pushed with this documentation checkpoint.
