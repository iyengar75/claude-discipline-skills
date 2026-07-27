# Verified checkpoint — 2026-07-27

Project: `/mnt/c/Users/lucas/Documents/Unreal Projects/Apex_SF_2`

## Completed

- Native retarget class:
  - `Source/Apex_SF_2/Public/ApexRetargetAnimInstance.h`
  - `Source/Apex_SF_2/Private/ApexRetargetAnimInstance.cpp`
- Runtime selection updated in `ApexClinicalRuntimeSubsystem.cpp`.
- Unsafe `-SF2RepairRetargetProfile` path removed from `Apex_SF_2.cpp`.
- Obsolete Python mutator `Content/Python/migrate_generic_retarget_ue58.py` retired.
- Apex Academy façade and specialty navigation work landed in:
  - `ApexHospitalEntrance.cpp/.h`
  - `ApexRenalEncounter.cpp`

## Verified

- Editor build passed.
- Multiple game runs reported zero `Accessed None` errors.
- Native retarget reported ready.
- Nine sampled target bones changed.
- Pawn displacement was approximately 31–32 metres.
- Legacy `ABP_GenericRetarget` hash remained:
  `7f9f964703c06d2802a228ef9a7906c0fe390e94f9edfb5b4f637a4d18c82978`

## Pending

- Close 20 missing MetaHuman/Echo packages using the matching UE5.8 Game Animation Sample.
- Re-run full dependency, build, runtime, and visual validation.
- Obtain fresh visible capture of the Apex Academy façade, navigation signs, and encounter-office routing.
