# Portable connections

Required:

- Windows 11 and a BlendCap-compatible NVIDIA GPU/driver.
- UE 5.8 with Live Link Hub, Capture Manager Editor, MetaHuman Animator/Body
  Tracker/Live Link, Python Editor Script, Editor Scripting, Live Link, and
  RigLogic.
- Blender 4.2+; verified with 5.1.
- Licensed BlendCap 1.0.4 environment and private weights, transferred only
  under their license.
- FFmpeg/ffprobe, Git, and authenticated GitHub CLI/app.

Optional durable memory: an authenticated Obsidian connector or confirmed local
vault REST endpoint. Store Markdown under `/memory`, `/workflows`, and `/skills`
and read every write back. Never guess a vault/remote or store secrets.

Credentials stay in the host credential manager or environment. Check only
presence/readiness; never print values. GitHub uses `gh auth status` or its app.
Obsidian REST/MCP uses its configured URL and host-stored token. Epic backend
operations use the signed-in Epic session when required.
