#!/usr/bin/env python3
"""Read-only readiness report for the hybrid headless mocap pipeline."""

import argparse
import hashlib
import json
import shutil
from pathlib import Path


def info(path):
    path = Path(path).resolve()
    return {"path": str(path), "exists": path.is_file()}


def digest(path):
    value = hashlib.sha256()
    with Path(path).open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    for name in ("project", "video", "blendcap-root", "blender",
                 "unreal-editor-cmd", "live-link-hub"):
        parser.add_argument("--" + name, required=True)
    args = parser.parse_args()
    root = Path(args.blendcap_root).resolve()
    py = [root / "venv/Scripts/python.exe", root / "venv/bin/python"]
    checks = {
        "project": info(args.project),
        "video": info(args.video),
        "blender": info(args.blender),
        "unreal_editor_cmd": info(args.unreal_editor_cmd),
        "live_link_hub": info(args.live_link_hub),
        "blendcap_python": {
            "path": str(next((p for p in py if p.is_file()), py[0])),
            "exists": any(p.is_file() for p in py),
        },
        "blendcap_body_cli": info(root / "save_mhr_data.py"),
        "blendcap_face_cli": info(root / "save_face_data.py"),
        "blendcap_bvh_cli": info(root / "npz_to_bvh.py"),
        "ffmpeg": {"path": shutil.which("ffmpeg"), "exists": bool(shutil.which("ffmpeg"))},
        "ffprobe": {"path": shutil.which("ffprobe"), "exists": bool(shutil.which("ffprobe"))},
    }
    ready = all(item["exists"] for item in checks.values())
    print(json.dumps({
        "schema": 1,
        "ready": ready,
        "checks": checks,
        "video_sha256": digest(args.video) if Path(args.video).is_file() else None,
        "next": "normalize-and-fixture" if ready else "repair-preflight",
    }, indent=2))
    return 0 if ready else 2


if __name__ == "__main__":
    raise SystemExit(main())
