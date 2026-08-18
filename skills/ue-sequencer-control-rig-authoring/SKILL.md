---
name: ue-sequencer-control-rig-authoring
description: Author Control Rig animation into a Level Sequence from Python/MCP in Unreal 5.8 without the silent no-ops. Use this whenever you are keyframing a Control Rig headlessly, calling ControlRigSequencerLibrary, writing to MovieScene channels, creating a Control Rig asset via create_asset, or debugging keys that "wrote successfully" but read back as zero. Also use it when a Sequencer or Control Rig operation reports success and nothing appears in the timeline.
---

# Authoring Control Rig into Sequencer from code (UE 5.8)

Four operations in this pipeline report `success: true` and do nothing. Each one below cost a
debug cycle; the pattern that catches all four is the same — **read the value back, never trust
the return.**

## 1. `create_asset` drops `options{}` — the rig comes back with zero bones

```
create_asset(asset_type='ControlRig', options={'skeletal_mesh': '...'})
  -> success:true, preview_skeletal_mesh:"", bones_imported:0     # empty rig
create_asset(asset_type='ControlRig', skeletal_mesh_path='...')
  -> success:true, bones_imported:170                             # correct
```
The mesh is a **top-level `skeletal_mesh_path` argument**, not a member of `options`. An
options-dict that the factory doesn't understand is discarded silently. **Check
`bones_imported` on every rig you create** — a rig with no bones accepts no bone-targeted
controls, and the failure surfaces much later as "control_name is required" style noise.

## 2. A Control Rig section is created UNBOUNDED — keys have nowhere to land

`add_control_rig_track` gives you a track and a section, but the section has **no start frame**:

```python
sec.get_start_frame()   # MovieSceneControlRigParameterSection: Section does not have a start frame
sec.set_range(0, 2337)  # display-rate frames
```
Until the range is set, key writes are accepted and discarded. Setting the *sequence* playback
range (`set_sequence_playback_settings`) does **not** set the *section* range — they are separate,
and only the section one gates keying.

## 3. `ControlRigSequencerLibrary` setters are editor-interaction APIs

`set_local_control_rig_transform` / `set_local_control_rig_euler_transform` return `None` and
write nothing when the sequence is not open in the Sequencer editor. There is no error. The
getter then returns `0.0` for every frame, which reads exactly like "the value really is zero".

**The reliable path is to write the MovieScene channels directly**, which works headlessly:

```python
sec   = seq.get_bindings()[0].get_tracks()[0].get_sections()[0]
chans = list(unreal.MovieSceneSectionExtensions.get_all_channels(sec))
# per control, in order: Location XYZ (0,1,2), Rotation XYZ (3,4,5), Scale XYZ (6,7,8)
roll_ch, pitch_ch = chans[3], chans[4]
pitch_ch.add_key(unreal.FrameNumber(f), value, 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)
```

Also note `euler` vs plain: `set_local_control_rig_euler_transform` documents *"should be a
EulerTransform control"*. Calling it on a `Transform` control is another silent no-op.

## 4. Channel names carry a shifting numeric suffix — index, then assert

`get_all_channels()` names look like `Ctrl_Knee_L.Rotation.Y_0` when printed but come back as
`..._2` later, and the FName does not key a Python dict by its printed form. Address channels
**positionally** and then assert on the name so a layout change fails loudly instead of writing
rotation into scale:

```python
roll_ch, pitch_ch = chans[3], chans[4]
assert "Rotation.X" in str(roll_ch.get_name())
assert "Rotation.Y" in str(pitch_ch.get_name())
```

## Rotation component mapping (gets inverted constantly)

| UE Rotator | axis | in a `Rotation.*` channel |
|---|---|---|
| Roll  | X | `Rotation.X` |
| Pitch | Y | `Rotation.Y` |
| Yaw   | Z | `Rotation.Z` |

`unreal.Rotator` POSITIONAL order is `(roll, pitch, yaw)` while UECP's `value=[LX,LY,LZ,Pitch,
Yaw,Roll]` is the reverse. **Always pass Rotator components as keywords** —
`unreal.Rotator(roll=r, pitch=p, yaw=0.0)` — so the two conventions cannot silently swap.

## Verification that actually proves something

1. **Read the keys back** with `ch.get_keys()` → `k.get_time().frame_number.value` / `k.get_value()`
   and diff against what you commanded. Key COUNT alone is not enough — 13 keys of the wrong value
   is still 13 keys.
2. **Sample the interior.** Endpoints agreeing proves nothing about a curve; check that a ramp
   is actually ramping (`len(set(values)) > 1`).
3. **Keep a static-hold frame as a negative control** — a frame inside a held phase must read the
   held value exactly. If it drifts, something is interpolating that shouldn't.
4. **Then open the editor and scrub it.** Channels holding correct numbers is not a correct
   performance; see `headless-production-needs-editor-validation`.

## Order that works

    create_asset(skeletal_mesh_path=...)   -> assert bones_imported > 0
    add_rig_control / add_rig_socket       -> read one back with get_rig_control
    build_rig_logic + compile_control_rig  -> assert num_errors == 0
    save_asset                             -> stat the .uasset on disk
    spawn actor (SkeletalMeshActor via Python; spawn_actor rejects skeletal meshes)
    create LevelSequence + set_sequence_playback_settings(frame_rate, duration)
    add_control_rig_track
    sec.set_range(start, end)              <- REQUIRED, easy to miss
    write channels directly + read back
