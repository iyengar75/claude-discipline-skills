#!/usr/bin/env python3
"""Audit the minimum UE 5.8 GASP→MetaHuman retarget package closure."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


REQUIRED = (
    "Content/Blueprints/RetargetedCharacters/ABP_GenericRetarget.uasset",
    "Content/MetaHumans/Common/Common/Rigs/IK_Metahuman_Retarget.uasset",
    "Content/MetaHumans/Common/Common/Rigs/RTG_UEFN_to_Metahuman_nrw.uasset",
    "Content/MetaHumans/Common/Common/Rigs/RTG_UEFN_to_Metahuman_ovw.uasset",
)


def digest(path: Path) -> str:
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    parser.add_argument("--source-project", type=Path)
    args = parser.parse_args()

    failed = False
    for relative in REQUIRED:
        target = args.project / relative
        if not target.is_file():
            print(f"MISSING {relative}")
            failed = True
            continue
        target_hash = digest(target)
        line = f"OK {relative} sha256={target_hash}"
        if args.source_project:
            source = args.source_project / relative
            if source.is_file():
                source_hash = digest(source)
                line += f" source_sha256={source_hash} match={source_hash == target_hash}"
        print(line)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
