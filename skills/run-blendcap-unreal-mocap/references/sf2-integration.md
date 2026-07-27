# Apex SF2 integration

- Engine: Unreal Engine 5.8.
- Player wrapper: `/Game/Apex/Characters/BP_SF2_GASP_MetaHuman`.
- Preserve inherited `CharacterMesh0` as the hidden, ticking GASP driver.
- Preserve `ABP_GenericRetarget` and the matching UEFN-to-MetaHuman retargeter.
- Import examination captures as named animation assets beneath an Apex-owned
  clinical-animation folder; do not overwrite GASP or MetaHuman common assets.
- Cardiovascular first slice: `CV-SHOCK-001`, implemented in the east operating
  room with runtime proof and a 77-row QBank documented in
  `Documentation/Production/CARDIOVASCULAR_VERTICAL.md`.
- Lovable project ID is documented in `Documentation/SF2_ORGAN_SYSTEM_VERTICALS.md`.
  Verify live IDs through the connected service before writes; never infer them.
- Use Unreal commandlets/native automation while `UnrealMCPServer` remains
  disabled and unvalidated for UE 5.8.

For a physical exam, define a motion contract before capture: performer,
patient/clinician role, body region, hand contacts, facial intent, root-motion
policy, duration, loop policy, target skeleton, target MetaHuman, and acceptance
metrics. Contact-rich maneuvers may need authored IK/contact corrections after
markerless capture.
