# Portable skills and connection contract

This repository is designed for Codex Desktop, Claude Desktop/Cowork, and other
agents that can read `SKILL.md`.

For the BlendCap-to-Reallusion workflow, load
`skills/resume-apex-sf2-blendcap-cc3/SKILL.md`, then its `references/checkpoint.md`
and `references/connections.md`. Resolve all paths locally on the new computer.
Required capabilities are Blender command-line mode, FFmpeg/FFprobe, Git, a
private authenticated GitHub connection, an Obsidian REST/MCP connection, and a
licensed BlendCap environment for new captures.

Never store API keys, licensed model weights, private media, or generated
character binaries in this repository. Use explicit-path staging in dirty
worktrees, verify GitHub by remote readback, and verify Obsidian writes by
reading the note back and comparing its digest.
