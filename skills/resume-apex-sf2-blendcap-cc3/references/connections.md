# Portable connection requirements

## Local tools

- Windows 11 with WSL path interoperability
- Unreal Engine 5.8
- Blender 5.1 or later
- FFmpeg/FFprobe
- Git and GitHub CLI
- Purchased BlendCap 1.0.4 installation and its private environment when a new
  capture is requested

## GitHub

- Prefer the GitHub MCP/app when available.
- Otherwise require authenticated `gh` and a verified private repository
  remote.
- A Windows environment variable named `GITHUB_API_KEY` may exist, but never
  print, serialize, commit, or paste its value.
- Inspect `git status`, branch, diff, and remote before staging.
- Stage explicit paths in mixed worktrees.

## Obsidian

- Prefer an installed Obsidian MCP connector.
- Otherwise use the locally installed Obsidian REST API after verifying its
  health endpoint and vault scope.
- A Windows environment variable named `OBSIDIAN_API_KEY` may exist, but never
  print, serialize, commit, or paste its value.
- Treat vault names and note paths as owner data. Confirm the destination before
  writing when multiple vaults are available.
- Read back the created note before claiming synchronization.

## Desktop portability

- OpenAI/Codex/ChatGPT Desktop: install the skill folder or its `.skill`
  archive with `SKILL.md` and `agents/openai.yaml`.
- Claude Desktop/Cowork: import the same `.skill` archive; `SKILL.md` contains
  the portable workflow and does not assume an OpenAI-only runtime.
- Resolve paths and credentials locally on each computer; never bake machine
  secrets into the package.
