# Claude Code CLI runtime

Install this folder under `~/.claude/skills/claude-code-blendcap-sf2` and
install the sibling `run-blendcap-unreal-mocap` skill. Invoke with:

`Use $claude-code-blendcap-sf2 to preflight and deploy <clip> into <SF2 station>.`

Launch Claude Code with the permissions approved by the workstation owner.
Do not encode bypass flags inside this skill. Use strict MCP configuration for
file-only workers and reserve mutation/publication for the Executor.

Use authenticated `gh` for GitHub publication. Use the configured Obsidian MCP
server when reachable, otherwise write additively to the known vault and commit
through a clean Git worktree. Never print token values.

Deployment is complete only after the imported animation exists, the station
interaction selects it, the target map loads, runtime evidence is present, and
visual/contact review is recorded.
