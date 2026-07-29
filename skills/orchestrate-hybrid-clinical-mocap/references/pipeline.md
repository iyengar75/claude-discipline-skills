# Hybrid pipeline

`source -> CFR master -> isolated performer -> {BlendCap, Unreal Capture Data} -> canonical tracks -> channel QC -> constrained correction -> MetaHuman animation -> playback proof`

BlendCap and MetaHuman Animator are independent estimators. Their useful
symbiosis occurs at explicit artifact boundaries: identical input/mask,
comparable QC, a verified common skeleton/reference pose, region selection, and
contact-aware correction. Never average BVH Euler channels with MetaHuman
controls.

For Lachman capture require one stable patient identity, finite continuous
transforms, plausible tested-knee flexion/anterior translation, supported
pelvis/head/scapulae/resting leg/forearms, bounded contact drift and table
penetration, and lateral/overhead proof renders.

Diagnose jitter in order: CFR/dropped frames, identity/crop, confidence/root and
bone jerk, reference basis, occlusion gaps, outlier rejection, confidence-aware
interpolation, minimal zero-phase smoothing, joint limits/contact projection,
then raw-versus-corrected metric comparison. Filtering must not erase the
clinical displacement.

For unattended runs, the executor writes a new hash-addressed run directory.
The evaluator checks freshness, schema, hashes, numeric QC, and proof frames.
Oversight promotes only machine-readable `PASS`; configuration failures do not
retry indefinitely.
