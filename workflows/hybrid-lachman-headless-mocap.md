# Hybrid Lachman headless mocap

Status: failed experiment archived. No generated Lachman animation is approved
for production or MetaHuman promotion.

Read
[`references/BlendCap_Documentation_v1.0.4.pdf`](references/BlendCap_Documentation_v1.0.4.pdf)
before planning another BlendCap capture. Verify the PDF against
[`references/BlendCap_Documentation_v1.0.4.SOURCE.md`](references/BlendCap_Documentation_v1.0.4.SOURCE.md).

1. Normalize the source to CFR and preserve its SHA-256 and frame map.
2. Detect every performer on every fixture frame. Preserve all candidates and
   semantic role assignments; never use largest-box plus greedy IoU as identity
   proof.
3. Stop when a nominal single-person proxy contains multiple people in more
   than 1% of frames, any identity swap, or an unreported tracking gap.
4. Define the clinical contract before capture: tested side, knee angle,
   distal-femur stabilization, proximal-tibia grip, slight external rotation,
   anterior translation/release, and required proof views.
5. Run only the same representative 3–5 second fixture through BlendCap and
   Unreal Markerless. Cold-read both outputs; asset existence is not motion.
6. Capture the patient body and only the examiner chains actually visible.
   Author a stable standing lower body when the examiner is cropped.
7. Calibrate source joint targets against the rig's measured base pose.
8. Audit every frame for joint steps, hand contact, facing, joint limits,
   penetration, table clearance, identity, and timing before rendering.
9. Require identical-config fixture repeatability. Visual/anatomical FAIL
   overrides numerical PASS.
10. Solve the full clip only after the fixture passes twice. Retarget to
    MetaHuman only after the complete proxy proof is explicitly approved.

## Failure memory

The 2026-07-28 and 2026-07-29 candidates are rejected. The post-cut clip
contained multiple person candidates on all 438 frames. Sparse renders hid
identity contamination, 20–30 degree knee spikes, incorrect flexion
calibration, backward-facing reach solutions, and torso backbends. Unreal
assets existed without trustworthy cold-readable bone tracks. Smoothing and
contact IK could make bad motion numerically smooth but did not make it
clinically correct.

Do not preserve full-size rejected scenes and lossless render sequences.
Preserve source media privately, scripts, manifests, metrics, failure reports,
and small proof evidence.
