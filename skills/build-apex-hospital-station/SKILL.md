---
name: build-apex-hospital-station
description: Build, extend, resume, or validate a playable Apex Academy clinical station in the Apex_SF_2 Unreal Engine 5.8 hospital project. Use for room selection, branded wayfinding, automatic doors, clinical evidence interactions, station menus, organ-system cases, balanced lighting, and headless Unreal proof while preserving the proven GASP-to-MetaHuman locomotion chain.
---

# Build Apex Hospital Station

Build one evidence-backed clinical slice at a time.

## Discover and protect

1. Read `references/project-contract.md`.
2. Inventory the target map, exact room actors, doors, and equipment before editing.
3. Preserve the native GASP pawn, hidden animation driver, retarget assets, and MetaHuman visual override.
4. Record acceptance gates: room, branding, entrance, real door, threshold, menu, case UI, assessment behavior, lighting, and runtime evidence.

## Implement

- Prefer project C++ when binary Blueprint mutation is unreliable.
- Use the existing operating room as the cardiovascular Cardiac Cath + Resuscitation Lab.
- Use the Apex navy, cyan, gold, white, and muted blue-gray palette.
- Label choices A–D, vary the correct option position, and show selected-answer feedback plus explanations.
- Emit stable log sentinels for entrance discovery, door opening, threshold entry, case identity, and proof completion.
- Keep lighting conservative; compile success does not establish visual quality.

## Validate

1. Build the editor target with the explicit Unreal Engine 5.8 path.
2. Launch the explicit project and map headlessly for deterministic proof.
3. Inspect the newest complete log and run the project validator.
4. Launch a visible gameplay pass and inspect entrance, locomotion, doors, room exposure, menu, and assessment.
5. Mark a visual gate `UNVERIFIED` whenever the capture is absent, black, overexposed, or from the wrong application.
6. Require an independent evaluator before declaring the station GREEN.

## Pause and publish

Write memory before outward sync. Record exact local files, proof state, first resume gate, and known failures. Commit only scoped files in a confirmed Git worktree. Never initialize Git in the Unreal project merely to satisfy publication, never expose secrets, and never reconcile an unhealthy Obsidian index automatically.
