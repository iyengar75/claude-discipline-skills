# Project pause — Apex SF2 BlendCap CC3

Paused: 2026-07-28

Owner directive: pause the fleet and resume from this exact checkpoint upon
return.

## Fleet

- Secretary 1 — Peggy: paused; media inventory complete.
- Secretary 2 — Warburg: paused; BlendCap preflight checkpoint preserved.
- Secretary 3 — Curie: paused; orchestration/portability audit preserved.
- Orchestrator: paused after completing and validating the CC3 animation import.

## Delivered state

- The CC3 character package is in Apex_SF_2 under
  `Content/RLContent/CC3_Base_Plus`.
- The accepted 10-second clinical animation is
  `Motion/Clinical/AN_AbdExam_Doctor_First10s_CC3`.
- Blender and FBX handoff artifacts remain under
  `Saved/Mocap/AbdExam_Doctor_First10s`.
- Unreal logged `APEX_CC3_ANIMATION_IMPORT_OK` and validated the animation.

## Resume

Load `resume-apex-sf2-blendcap-cc3` and begin with its checkpoint. Do not rerun
capture or migrate the character again. Ask the owner to select visual preview,
facial mapping, lower-body IK correction, or scene integration as the next gate.
