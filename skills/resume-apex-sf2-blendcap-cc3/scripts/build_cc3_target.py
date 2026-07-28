"""Build a clean CC3 Blender retarget target.

Run with Blender:
  blender -b --python build_cc3_target.py -- source.fbx target.blend
"""

import sys
from pathlib import Path

import bpy


def main() -> None:
    if "--" not in sys.argv or len(sys.argv[sys.argv.index("--") + 1 :]) != 2:
        raise SystemExit("Expected: -- SOURCE_FBX TARGET_BLEND")
    source_arg, target_arg = sys.argv[sys.argv.index("--") + 1 :]
    source = Path(source_arg).resolve()
    target = Path(target_arg).resolve()
    if not source.is_file():
        raise FileNotFoundError(source)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.fbx_import(filepath=str(source))
    scene = bpy.context.scene
    scene.render.fps = 30
    scene.render.fps_base = 1.0
    scene.frame_start = 1
    scene.frame_end = 300

    armatures = [obj for obj in scene.objects if obj.type == "ARMATURE"]
    if len(armatures) != 1:
        raise RuntimeError(f"Expected one armature, found {len(armatures)}")
    armature = armatures[0]
    armature.name = "CC3_Base_Plus_Armature"
    armature.data.name = "CC3_Base_Plus_Skeleton"
    scene["apex_source_fbx"] = str(source)
    scene["apex_capture_contract"] = "first 10 seconds; 30 fps; frames 1-300"
    scene["apex_capture_status"] = "UNRUN until BlendCap preflight is ready"

    target.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(target))
    print(
        "APEX_CC3_TARGET_READY "
        f"file={target} bones={len(armature.data.bones)} "
        f"objects={len(scene.objects)}"
    )


if __name__ == "__main__":
    main()
