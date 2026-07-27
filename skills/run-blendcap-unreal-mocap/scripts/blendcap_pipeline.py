#!/usr/bin/env python3
"""Non-secret BlendCap readiness audit and deterministic command planner."""

import argparse
import json
import os
from pathlib import Path


def python_path(root: Path) -> Path:
    win = root / "venv" / "Scripts" / "python.exe"
    return win if win.exists() else root / "venv" / "bin" / "python"


def readiness(root: Path, blender: Path | None) -> dict:
    required_code = ["save_mhr_data.py", "save_face_data.py", "npz_to_bvh.py"]
    weights = {
        "sam_checkpoint": root / "checkpoints" / "sam-3d-body-dinov3" / "model.ckpt",
        "sam_model": root / "checkpoints" / "sam-3d-body-dinov3" / "assets" / "mhr_model.pt",
        "sam_model_config": root / "checkpoints" / "sam-3d-body-dinov3" / "model_config.yaml",
        "yolo_pose": root / "checkpoints" / "yolo" / "yolo11m-pose.pt",
    }
    checks = {name: path.is_file() for name, path in weights.items()}
    checks.update({name: (root / name).is_file() for name in required_code})
    checks["venv_python"] = python_path(root).is_file()
    if blender:
        checks["blender"] = blender.is_file()
    return {
        "addon_root": str(root.resolve()),
        "checks": checks,
        "ready_for_capture": all(checks.values()),
        "optional_moge": (root / "checkpoints" / "moge-2-vits-normal" / "model.pt").is_file(),
    }


def plan(args: argparse.Namespace) -> dict:
    root = Path(args.addon_root)
    video = Path(args.video).resolve()
    out = Path(args.output_dir).resolve()
    py = python_path(root).resolve()
    body = out / "body.npz"
    face = out / "face.npz"
    common = ["--start-frame", str(args.start_frame), "--max-frames", str(args.max_frames)]
    commands = [
        [str(py), str((root / "save_mhr_data.py").resolve()), "--video", str(video),
         "--output", str(body), *common],
        [str(py), str((root / "save_face_data.py").resolve()), "--video", str(video),
         "--body", str(body), "--output", str(face), *common],
    ]
    for mode in ("body", "hands", "face", "root", "both"):
        commands.append([
            str(py), str((root / "npz_to_bvh.py").resolve()),
            "--input", str(body), "--face", str(face), "--export", mode,
            "--output", str(out / f"{mode}.bvh"),
            "--fps-override", str(args.fps), "--root-motion",
        ])
    return {
        "schema": 1,
        "input": str(video),
        "output_dir": str(out),
        "fps": args.fps,
        "frame_span": {"start": args.start_frame, "max_frames": args.max_frames},
        "commands": commands,
        "note": "Review with each bundled CLI --help before execution; this manifest does not install dependencies or accept licenses.",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="action", required=True)
    pre = sub.add_parser("preflight")
    pre.add_argument("--addon-root", required=True)
    pre.add_argument("--blender")
    planned = sub.add_parser("plan")
    planned.add_argument("--addon-root", required=True)
    planned.add_argument("--video", required=True)
    planned.add_argument("--output-dir", required=True)
    planned.add_argument("--fps", type=float, required=True)
    planned.add_argument("--start-frame", type=int, default=0)
    planned.add_argument("--max-frames", type=int, default=0)
    args = parser.parse_args()
    if args.action == "preflight":
        result = readiness(Path(args.addon_root), Path(args.blender) if args.blender else None)
    else:
        result = plan(args)
    print(json.dumps(result, indent=2))
    return 0 if args.action == "plan" or result["ready_for_capture"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
