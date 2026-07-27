# BlendCap 1.0.4 pipeline contract

## Readiness

- Blender: 4.2 minimum; this workstation has 5.1.2.
- Python environment: `<addon-root>/venv` using Python 3.12.
- Required weights: SAM 3D Body `model.ckpt`, `assets/mhr_model.pt`, model
  config, and YOLO11m pose. MoGe is recommended. MediaPipe face models may be
  downloaded on first face run.
- NVIDIA path: pinned CUDA 12.8 PyTorch packages; RTX 20 through RTX 50 are
  supported. Record GPU, driver, VRAM, and backend.

## Artifact graph

`source video -> normalized CFR MP4 -> body NPZ -> face NPZ -> split/combined BVH -> retargeted baked FBX -> Unreal animation`

Body and face must use the same FPS and frame span. Keep:

- body NPZ: body pose, camera translation, tracking metadata;
- face NPZ: 478 landmarks, 52 blendshapes, gaze, facial transform, detection;
- body BVH;
- hands BVH;
- face BVH;
- root BVH;
- combined BVH for inspection only;
- command manifest and QC report.

## Quality gates

- All transforms finite; no NaN or infinity.
- Source, NPZ, BVH, and FBX agree on FPS and frame count.
- Expected body and both five-finger chains exist.
- Root discontinuities and foot sliding remain below clip-specific thresholds.
- Finger excursion is non-zero for an examination requiring dexterity.
- Face detection coverage is reported; low coverage blocks facial acceptance.
- Retarget uses an explicit source/target reference pose and bone map.
- Short fixture repeated twice yields matching hashes where deterministic and
  equivalent metrics where GPU inference is not bitwise deterministic.

## License and privacy boundary

The purchased individual license permits one person's use on their own
machines. Generated animation belongs to the licensee. The add-on source and
dependencies have separate GPL/AGPL/Meta/ICT terms. Do not publish the add-on,
environment, model weights, or patient media. Use consented/de-identified
recordings for clinical demonstrations.
