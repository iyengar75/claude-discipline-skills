# Codex CLI runtime

Install this folder under `~/.codex/skills/codex-blendcap-sf2` and install the
sibling `run-blendcap-unreal-mocap` skill. Invoke with:

`Use $codex-blendcap-sf2 to preflight and deploy <clip> into <SF2 station>.`

Codex should use local shell and project files for Blender/Unreal automation,
the GitHub connector or authenticated `gh` for publication, and a configured
Obsidian connector or the local vault for durable memory. Keep credentials in
the host credential store/environment and print only connection readiness.

Deployment is complete only after the imported animation exists under an
Apex-owned content path, the target map loads, the interaction selects it, the
runtime validator passes, and a visual/contact review is recorded.
