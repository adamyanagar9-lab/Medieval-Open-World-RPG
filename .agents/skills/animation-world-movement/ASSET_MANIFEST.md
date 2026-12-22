# Animation & World Movement — Asset Manifest

This manifest distinguishes confirmed archive files from Roblox-native systems that Codex must create or configure. Archive presence does not prove Studio import, rigging, or animation support.

## Confirmed archive references

| Exact archive path | Confirmed format | Appropriate use | Important limitation |
|---|---|---|---|
| `EA03_Nature_Tree_02b.glb` | GLB model | Tree/foliage target for restrained wind-response experiments | No animation rig or clip confirmed |
| `EA03_Nature_Bush_03a.glb` | GLB model | Bush/foliage target for subtle movement experiments | No animation rig or clip confirmed |
| `EA03_Prop_Pier_03d.glb` | GLB model | Static water-adjacent environment reference | Not an animated water asset |
| `EA03_Prop_Town_Bench_01a.glb` | GLB model | Static prop reference; potential nearby NPC interaction staging | No animation data confirmed |

## Animation assets not confirmed
- No dedicated animation clips, animation controllers, rigged foliage, cloth/banner simulation assets, torch/campfire effect models, waterfall meshes, or water-effect packs have been confirmed in the inspected archives.
- Do not invent asset filenames or describe the four references above as animated/rigged.
- If additional animation assets are discovered in the repository or Studio, inspect their exact names and capabilities before adding them here.

## Roblox-native systems to create/configure
- `Animator` — character animation playback under a valid rig.
- `AnimationController` — animation playback for non-Humanoid rigs where appropriate.
- `TweenService` — bounded, reusable cosmetic transitions and light/prop motion.
- `ParticleEmitter` + `Attachment` — localized rain, spray, smoke, embers, and ambient particles.
- `Beam` and `Trail` — selective continuous effects where visually justified.
- `Workspace.GlobalWind` — shared environmental wind direction/strength.
- `Lighting` and `Atmosphere` — coordinate ambient visibility with weather and time of day.
- `Sound` / `SoundService` — optional ambient movement cues, with controlled volume and cleanup.

These are Roblox engine systems, not files found in the uploaded archives. Codex must create and configure them in the project as needed.

## Asset handling rules
1. Prefer the confirmed GLB references only after checking their actual imported instances.
2. Do not import duplicate GLB and FBX versions of the same model into the live place without a deliberate reason.
3. Do not add placeholder animation IDs or claim animation playback works without a valid asset ID and runtime verification.
4. Record any newly discovered asset using its exact path and verified capability.
