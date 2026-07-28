# Resume Apex SF2 BlendCap-to-CC3

1. Load `skills/resume-apex-sf2-blendcap-cc3/SKILL.md`.
2. Reconcile the checkpoint against current disk assets and logs.
3. Gate capture on the BlendCap preflight JSON, never an exit code.
4. Build the CC3 target with the bundled script when the target blend is empty.
5. Reuse the accepted 300-frame capture unless the owner asks for a recapture.
6. Validate body, both finger chains, face curves, in-place root, FPS, frame
   count, proof renders, and clean FBX round-trip.
7. At hard cuts, create separate takes or explicitly bridge rotations; never
   interpolate camera-relative root translations between shots.
8. Update dated memory, package the skill, then mirror and publish explicit
   paths only.
9. For a supine patient, follow
   `skills/resume-apex-sf2-blendcap-cc3/references/supine-retarget.md` and
   `workflows/blendcap-supine-cc3-unreal.md`.
