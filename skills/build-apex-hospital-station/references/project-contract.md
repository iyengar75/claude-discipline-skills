# Portable project contract

- Engine: Unreal Engine 5.8.
- Project file: `Apex_SF_2.uproject`.
- Source hospital map: `/Game/Hospital/Maps/Demonstration`.
- Clinical hub map: `/Game/Apex/Maps/SF2_Hospital_ClinicalHub`.
- Proven pawn: `/Game/Apex/Characters/BP_SF2_GASP_MetaHuman`.
- Cardiovascular case: `CV-SHOCK-001`.
- Cardiovascular room: east operating room, center `(956.009, 1676.067, 780.000)`.
- Real door: `BP_Operating_Room_Door2`, location `(776.998, 1411.903, 780.000)`.

Required log evidence:

- `SF2_ENTRANCE_SIGN_READY`
- `SF2_ENTRANCE_DOOR_OPENED`
- `SF2_STATION_DOOR_OPENED system=CARDIOVASCULAR`
- `SF2_STATION_ENTERED system=CARDIOVASCULAR`
- `Configured clinical slice case=CV-SHOCK-001`

Expected connections on another computer:

- A local licensed Unreal Engine 5.8 installation.
- The complete private `Apex_SF_2` project and its marketplace/MetaHuman assets.
- Git authentication for the intended repository; use the host credential manager or `GITHUB_TOKEN`, never a committed token.
- An Obsidian-compatible local vault path for memory/workflow mirroring. Filesystem access is sufficient; an Obsidian REST plugin is optional and must be configured by endpoint plus an environment-variable name, never a stored secret.
- Codex/ChatGPT Desktop consumes `SKILL.md` plus `agents/openai.yaml`; Claude Desktop/Cowork consumes the same skill directory or `.skill` archive.
