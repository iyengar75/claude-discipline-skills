---
name: resume-apex-sf2-ue58-runtime
description: Resume, inspect, and extend the Apex_SF_2 Unreal Engine 5.8 project from the verified native retarget and Apex Academy hospital checkpoint. Use when returning to Apex SF2, ABP_GenericRetarget migration, hospital wayfinding, clinical encounter stations, or the pending MetaHuman/Echo dependency closure.
---

# Resume Apex SF2 UE5.8 Runtime

Resume from evidence, preserving the verified runtime contract.

## Start

1. Read `references/checkpoint.md`.
2. Open the project at the recorded path and inspect current files before editing.
3. Confirm the engine association remains UE5.8.
4. Preserve the native runtime retarget route and the legacy asset hash.
5. Continue the first unfinished gate: missing MetaHuman/Echo dependency closure.

## Non-negotiable architecture

- Keep `UApexRetargetAnimInstance` as the runtime retarget owner.
- Do not restore the obsolete runtime `IKRetarget IK Chains Controller` call.
- Do not mutate `ABP_GenericRetarget` in place.
- Keep the native readiness/failure logs explicit and fail closed when prerequisites are missing.
- Preserve GASP locomotion and the visual MetaHuman separation.

## Work order

1. Run the `repair-sf2-metahuman-dependencies` skill.
2. Rebuild `Apex_SF_2Editor Win64 Development`.
3. Run standalone/headless validation.
4. Require zero `Accessed None` events and zero missing-package `LoadErrors`.
5. Confirm native retarget readiness, moving target bones, and locomotion displacement.
6. Capture and visually inspect the Apex Academy façade and clinical navigation signs.
7. Continue encounter-office refinement only after these gates pass.

## Completion evidence

Report the build result, log paths, exact error counts, retarget readiness, motion evidence, visual-capture status, and any remaining blockers. Never claim visual GREEN from logs alone.
