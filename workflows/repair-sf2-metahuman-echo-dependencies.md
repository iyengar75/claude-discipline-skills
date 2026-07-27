# Repair Apex SF2 MetaHuman/Echo Dependencies

Status: **READY FOR NEXT SESSION**

1. Load `_ORCH/skills/cowork-export/resume-apex-sf2-ue58-runtime/SKILL.md`.
2. Load `_ORCH/skills/cowork-export/repair-sf2-metahuman-dependencies/SKILL.md`.
3. Reproduce and parse the latest missing-package log.
4. Verify source and target are UE5.8.
5. Use Unreal AssetTools migration from the UE5.8 Game Animation Sample, preserving exact `/Game` paths.
6. Migrate the minimal missing dependency closure.
7. Run dependency audit, MetaHuman roster audit, editor build, standalone runtime validation, and visual capture.
8. Accept only zero missing-package errors, zero `Accessed None`, native retarget readiness, changing target bones, locomotion displacement, and correct visible MetaHuman/Echo rendering.

Do not bulk-copy the entire MetaHumans tree and do not revive the obsolete IK-chain-controller Blueprint call.
