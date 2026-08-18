"""Apley's test — PRONE PATIENT, procedural. No motion capture.

The patient in Apley's grind/distraction is PASSIVE: prone, limb moved by the examiner.
That is a static prone pose plus commanded joint angles - it does not need, and is actively
harmed by, monocular pose estimation. A prone, occluded, passively-moved subject is close to
worst-case for a pose estimator (trained on upright, self-driven, visible people), which is
where the jitter came from. Nothing here is estimated, so nothing jitters.

Skeleton is imported from the bridge-probe fixture generator so this asset lands on the
EXACT rig ueApex's gate fixtures validate. Tested side = LEFT, matching the V6 record
(calf_l 88.9 deg).

Emits patient_apleys.bvh plus patient_apleys_commanded.json - a per-frame manifest of every
commanded angle, so this asset is gate-able by the same delivered-vs-commanded test as the
fixtures. An animation you cannot state the intended angle of cannot be verified.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.normpath(os.path.join(HERE, "..", "..", "_ORCH", "bridge-probe"))
sys.path.insert(0, PROBE)
import make_probe_bvh as P                      # reuse: hierarchy, JOINTS, ORDER, offsets

FPS = 30.0
TESTED = "LeftLeg"                              # LEFT, per the V6 record

# ── clinical timeline (frames are 1-based, inclusive) ────────────────────────
PHASES = [
    ("settle",              1,  30, "prone, at rest"),
    ("flexion_to_90",      31,  90, "examiner flexes knee 0 -> 90 deg"),
    ("hold_90",            91, 120, "test position held"),
    ("grind_external",    121, 165, "tibia externally rotated +25 and back"),
    ("grind_internal",    166, 210, "tibia internally rotated -25 and back"),
    ("settle_at_90",      211, 240, "held at 90 deg"),
]
TOTAL = 240
KNEE_MAX = 90.0
TIBIA_MAX = 25.0
PRONE_X = 90.0                                  # root +90 about X: spine +Y -> +Z, face down
ARM_DOWN_Z = -72.0                              # T-pose arms brought alongside the body

def smoothstep(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)

def knee_deg(f):
    """Commanded LEFT knee flexion, degrees, at 1-based frame f."""
    if f < 31:  return 0.0
    if f <= 90: return KNEE_MAX * smoothstep((f - 31) / 59.0)
    return KNEE_MAX

def tibia_deg(f):
    """Commanded tibial rotation at 90 deg flexion. + external, - internal."""
    if 121 <= f <= 165:
        return  TIBIA_MAX * smoothstep(min(1.0, (f - 121) / 22.0)) if f <= 143 \
           else TIBIA_MAX * smoothstep(max(0.0, 1 - (f - 143) / 22.0))
    if 166 <= f <= 210:
        return -TIBIA_MAX * smoothstep(min(1.0, (f - 166) / 22.0)) if f <= 188 \
           else -TIBIA_MAX * smoothstep(max(0.0, 1 - (f - 188) / 22.0))
    return 0.0

def motion_lines():
    lines = ["MOTION", f"Frames: {TOTAL}", f"Frame Time: {1.0/FPS:.6f}"]
    for f in range(1, TOTAL + 1):
        vals = []
        for name in P.ORDER:
            if name == "Hips":                       # 6ch: Xpos Ypos Zpos Zrot Xrot Yrot
                vals += [0.0, 10.0, 0.0, 0.0, PRONE_X, 0.0]
                continue
            z = x = y = 0.0
            if name == TESTED:
                x = knee_deg(f)                      # flexion about X
                y = tibia_deg(f)                     # tibial rotation about Y
            elif name == "LeftArm":   z =  ARM_DOWN_Z
            elif name == "RightArm":  z = -ARM_DOWN_Z
            vals += [z, x, y]                        # Zrotation Xrotation Yrotation
        lines.append(" ".join(f"{v:.6f}" for v in vals))
    return lines

def manifest():
    return {
        "asset": "patient_apleys",
        "semantics": "commanded joint angles - nothing estimated",
        "fps": FPS, "frames": TOTAL, "tested_side": "LEFT", "tested_bone": TESTED,
        "root_prone_x_deg": PRONE_X,
        "phases": [{"name": n, "start": a, "end": b, "note": d} for n, a, b, d in PHASES],
        "commanded": [
            {"frame": f, "knee_flexion_deg": round(knee_deg(f), 4),
             "tibial_rotation_deg": round(tibia_deg(f), 4)}
            for f in range(1, TOTAL + 1)
        ],
        "gate": {
            "metric": "delivered vs commanded, MAGNITUDE AND DIRECTION",
            "tolerance_deg": 2.0,
            "note": "same gate as the bridge-probe fixtures; magnitude alone is direction-blind",
        },
    }

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "generated")
    os.makedirs(out, exist_ok=True)
    P.OFFSET.clear(); P.OFFSET.update(P.BASE_OFFSET)      # never inherit a fixture variant
    text = "\n".join(P.hierarchy() + motion_lines()) + "\n"
    bvh = os.path.join(out, "patient_apleys.bvh")
    with open(bvh, "w", newline="\n") as fh:
        fh.write(text)
    man = os.path.join(out, "patient_apleys_commanded.json")
    with open(man, "w") as fh:
        json.dump(manifest(), fh, indent=2)

    # self-check: the asset must say what it intends at every keyframe
    assert knee_deg(1) == 0.0 and abs(knee_deg(90) - 90.0) < 1e-9, "flexion ramp wrong"
    assert abs(knee_deg(240) - 90.0) < 1e-9, "should hold at 90"
    assert abs(tibia_deg(143) - 25.0) < 0.5, f"external peak {tibia_deg(143)}"
    assert abs(tibia_deg(188) + 25.0) < 0.5, f"internal peak {tibia_deg(188)}"
    assert tibia_deg(1) == 0.0 and abs(tibia_deg(240)) < 1e-9, "tibia must rest at 0"
    print(f"patient_apleys.bvh              {len(text)} bytes, {TOTAL} frames @ {FPS:g}fps")
    print(f"patient_apleys_commanded.json   manifest written")
    for n, a, b, d in PHASES:
        print(f"  f{a:>4}-{b:<4} {n:<16} knee {knee_deg(b):6.2f}  tibia {tibia_deg(b):7.2f}   {d}")
