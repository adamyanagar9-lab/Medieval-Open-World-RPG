---
name: animation-world-movement
description: Use when implementing or changing Roblox character or NPC animation playback, foliage sway, wind response, water motion, fire, smoke, flags, or other ambient world movement.
---

# Animation & World Movement

## Purpose
Make the medieval world feel inhabited and responsive without turning every object into a moving effect. Animation must reinforce place, weather, time of day, and gameplay readability.

## First actions
1. Read the root `AGENTS.md`, the approved world/map documentation, and the relevant world-building, environment, NPC, performance, and art-direction skills.
2. Inspect the actual Roblox place hierarchy and asset instances before changing anything. Do not assume a model is rigged, animated, or imported just because a matching archive file exists.
3. Identify which objects need motion, what drives it, and how the effect will be disabled or reduced on low-end devices.
4. Keep animation settings centralized and reusable; avoid one-off scripts scattered through the map.

## Visual direction
- Use restrained, grounded motion suitable for a serious Slavic-medieval fantasy setting.
- Prefer slow, subtle movement for large environmental elements; reserve faster motion for clear gameplay cues.
- Preserve silhouettes and readability. Movement must not make roads, doors, hazards, NPCs, or interactable objects harder to understand.
- Avoid uniform synchronized motion. Use deterministic phase offsets and small variation so repeated foliage or lights do not move in lockstep.
- Do not add decorative motion merely to make the scene busy.

## Environmental movement
### Foliage and wind
- Use `Workspace.GlobalWind` where appropriate and keep wind strength consistent with the shared environment/weather state. `GlobalWind` does not automatically sway arbitrary static MeshParts or Models; implement motion explicitly.
- For static tree and bush meshes, use lightweight, bounded motion only when the model can move without visibly separating roots, trunks, or attached parts.
- Prefer small pivot-based sway on a verified model hierarchy, or a compatible rig/bone-driven approach when the asset supports it. Roblox does not expose general-purpose custom shader authoring for ordinary MeshParts; do not imply that a custom shader is a routine option. Do not use physics constraints on hundreds of decorative plants.
- Vary phase and amplitude by plant size and exposure. Keep dense foliage movement subtle.
- Provide a reduced-effects setting and avoid per-frame work for distant or off-screen vegetation.

### Water and shoreline
- Build water movement from Roblox-native water/particle/beam/tween techniques or verified assets. Do not claim a static pier model is animated water.
- Keep shoreline foam, spray, and waterfall effects localized and low-cost.
- Avoid large numbers of transparent overlapping particles.
- Preserve safe navigation and clear visibility around bridges, docks, rivers, and hazards.

### Fires, smoke, flags, and ambient props
- Create torch/campfire flicker with a small number of coordinated light and particle changes, not many independent expensive loops.
- Use `ParticleEmitter`, `Attachment`, `Beam`, `Trail`, and `TweenService` only where they serve a visible purpose.
- Flags and banners require a verified cloth-capable mesh/rig or a Roblox-native approximation. Do not imply cloth simulation exists by default.
- Do not invent or reference unverified flag, torch, waterfall, or animation asset filenames.

## NPC and character animation
- Inspect rigs and available animation assets before wiring animation playback.
- Use `Animator` under a valid `Humanoid` or `AnimationController` as appropriate.
- Separate idle, locomotion, interaction, combat, and special-state animation priorities so they do not fight.
- Reuse animation tracks and stop/fade them cleanly when states change.
- Handle missing animation IDs and unavailable assets gracefully; never leave characters stuck in an invalid state.
- Keep NPC movement and animation state synchronized without making decorative animation drive authoritative gameplay.

## Implementation architecture
- Centralize tunable values such as sway amplitude, speed, particle rate, light flicker range, and effect quality.
- Use shared controllers/modules for foliage, ambient effects, and character animation where practical.
- Prefer event-driven updates, tweens, and bounded update loops. Avoid a separate permanent RenderStepped/Heartbeat connection for every object.
- Disconnect connections and clean up temporary effects when objects are removed or systems stop.
- Avoid unanchored decorative physics, excessive constraints, and replicated per-frame property changes.
- Keep server authority for gameplay-relevant state; cosmetic-only motion should be client-side where appropriate.

## Mobile performance and accessibility
- Profile on low-end Android as well as desktop.
- Use distance-based effect reduction, capped particle counts, and pooled/reused effects.
- Offer reduced ambient effects where feasible.
- Do not trade gameplay visibility or input responsiveness for decoration.
- Never promise a frame rate without a real device test.

## Validation checklist
- Confirm each target model's actual pivot, hierarchy, anchoring, rig, and attachment points.
- Confirm motion does not detach parts, clip through buildings, block paths, or distort collision.
- Confirm weather and wind systems share compatible settings.
- Confirm NPC animation transitions, interruption, death/respawn, and missing-asset behavior.
- Check client/server ownership and replication cost.
- Test with many instances, streaming enabled, and reduced-effects settings.
- Report exactly what was implemented, what was only configured, and what remains untested in Roblox Studio or on device.


## Downloaded character-pack integration
- Follow Documentation/ROBLOX_CHARACTER_ASSET_PIPELINE.md sections 2–6. Inspect the exact archive and verify licence, rig, joints, root, textures, and animation files.
- Target a fully articulated 3D character, never a billboard, sprite, or flat plane.
- Prefer R15-compatible rigs. Keep a custom humanoid rig only after verifying joints and Animator playback in Studio; do not call an arbitrary 25/26-bone skeleton R15.
- Build shared profiles for idle, walk, run, interaction/work, and role actions. Cache tracks, use priorities/fades, and handle missing IDs safely.
- Drive locomotion from Humanoid movement/state. A stationary NPC must not loop walk animation.
- Publish animations under the experience/group owner and keep real IDs in central config. Never invent IDs or claim supplied clips work without Studio testing.
