# Combat & Weapon Systems — Asset Manifest

## Inspection status
The inspected GLB archive contains 225 models. The current verified asset manifests do not establish a dedicated, combat-ready weapon set, weapon attachment models, character combat animations, or impact-effect pack.

No combat asset is marked as verified for use by this skill. Do not infer combat suitability from a filename or use an environmental prop as a weapon.

## Verified combat assets

| Asset category | Exact filename / Roblox asset ID | Status |
|---|---|---|
| Combat-ready weapon models | None confirmed | Await verified assets |
| Weapon attachment-ready models | None confirmed | Requires rig/attachment inspection |
| Combat animation pack | None confirmed | Requires compatible rig and verified IDs |
| Block/defence animation pack | None confirmed | Requires compatible rig and verified IDs |
| Hit/impact effects | None confirmed | Use restrained Roblox-native effects if approved |
| Combat audio | None confirmed | No verified asset IDs in inspected archives |

## Roblox-native implementation resources

These are engine systems, not imported combat assets:
- ServerScriptService for authoritative attack validation and damage resolution.
- ReplicatedStorage for shared weapon definitions and remote interfaces; sensitive decisions remain server-side.
- Players, Humanoid, and character lifecycle events for character state and health integration.
- Animator and Animation instances for presentation using verified animation IDs.
- Workspace spatial queries and raycasting for server-side hit validation.
- CollectionService tags or server-owned registries for identifying valid combat targets.
- ContextActionService or an equivalent touch-first input layer for player controls.
- Debris or explicit lifecycle cleanup for temporary effects.

Confirm API behaviour against the current Roblox engine version.

## Asset intake requirements
Before adding a weapon or combat asset:
1. Record its exact repository path or Roblox asset ID.
2. Verify ownership, licence, and permitted use.
3. Inspect scale, geometry, pivot, attachment points, and rig compatibility.
4. Confirm whether the model is visual-only or intended for gameplay interaction.
5. Check part count, collision setup, texture memory, and mobile rendering cost.
6. Test import and presentation in Roblox Studio.
7. Add the exact asset and its approved role to this manifest.

## Limitations
- This manifest does not provide weapon models, combat animations, damage values, or a working combat implementation.
- Roblox-native resources are implementation options, not downloaded assets.
- All weapon categories, balance values, PvP rules, and combat effects remain subject to approved game design.
