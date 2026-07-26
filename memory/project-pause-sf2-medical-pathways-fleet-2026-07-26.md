# Apex SF2 + Medical Pathways Fleet Pause — 2026-07-26

Status: **PAUSED BY OWNER**

Do not start new production work until the owner explicitly says to resume. Preserve the current working state and continue from this checkpoint upon return.

## Fleet checkpoint

- Hegel / evaluator_curie_heme: **GREEN**. All 15 hematology anchors were verified raw-contiguous; packages are present. No live deployment claim was made.
- Plato / evaluator_peggy_gi: **RED**. Only 3 of 15 GI anchors were raw-contiguous. Exact-source-path problems and a `TB-GI-002` mismatch remain. No live deployment evidence.
- Pascal / evaluator_warburg_neuro: **RED**. Pulse behavior-contract failures remain; the QBank is not present as a proper specification; no live deployment evidence.

Each evaluator was told to pause and preserve its exact verdict and evidence.

## Apex_SF_2 proven locomotion state

The working UE 5.8 GASP-to-MetaHuman state is restored and must be treated as immutable until a duplicate has passed validation.

- Root cause repaired: missing `Content/MetaHumans/Common/Common/Rigs/IK_Metahuman_Retarget.uasset`
- Proven retarget hash: `3ce5d07...`
- Proven `ABP_GenericRetarget.uasset` hash: `7f9f964...`
- Proof log: `Apex_SF_2/Saved/Logs/SF2_GASP_RollbackProof1.log`
- Canonical record: `Apex_SF_2/Documentation/Production/GASP_METAHUMAN_UE58_PROVEN_STATE.md`
- Proven backups:
  - `ABP_GenericRetarget.proven-working.uasset.bak`
  - `IK_Metahuman_Retarget.proven-working.uasset.bak`
  - `ApexClinicalRuntimeSubsystem.proven-working.cpp.bak`

The rollback proof records animated body bones, spine rotation deltas of 0.982/1.329/1.313 degrees, limb deltas of roughly 9–12 degrees, and 870.59 cm displacement.

### Non-regression rule

Do not mutate the canonical working `ABP_GenericRetarget` to suppress warnings or create a pass-through graph. That experiment caused an immediate A-pose regression. Test changes only on duplicates and promote only after automated dependency/hash checks plus visible locomotion proof.

## Portable skill

The repeatable skill is:

`Apex_SF_2/Content/skills/wire-gasp-any-character-ue58/`

Portable packages:

- `wire-gasp-any-character-ue58.skill`
- `wire-gasp-any-character-ue58.zip`

The skill includes OpenAI agent metadata, a portable YAML manifest for Cowork/Claude workflows, the UE 5.8 protocol, and an audit script.

## Resume order

1. Run the GASP dependency/hash audit before launching or editing locomotion assets.
2. Visually confirm the MetaHuman is animated by the native GASP pawn.
3. Continue hospital station functionality and media-widget integration without touching the proven locomotion chain.
4. Preserve Heme GREEN.
5. Repair GI exact anchors and `TB-GI-002`.
6. Repair Neuro behavior contracts and QBank specification.
7. Resume remaining organ-system production from the latest individual checkpoint.

## Sync safety

The local CPHS/Obsidian mirror is the durable checkpoint. The `obsidianNotes` Git repository contains extensive pre-existing staged deletions/reappearances and must not be committed until its index is reconciled without losing owner work.

Scoped GitHub publication completed:

- Repository: `iyengar75/claude-discipline-skills`
- Branch: `agent/pause-sf2-portable-gasp-skill`
- Commit: `dc4740d`
- Draft PR creation was attempted, but the connected token does not have `createPullRequest` permission. The pushed branch is preserved and ready for review or manual PR creation.
