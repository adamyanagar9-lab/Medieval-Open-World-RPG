# NPC AI & Behaviour — Asset Manifest

## Source and inspection scope
- Canonical model archive: repository-root `glb.zip`.
- The inspected archive contains 225 GLB models.
- This inventory distinguishes character assets from environmental props. A prop that depicts work or daily life is not an NPC character model.
- No dedicated humanoid NPC rig, civilian character, guard character, merchant character, or animal character model was confirmed in the inspected GLB inventory.
- This is an archive inventory, not proof of Roblox Studio import or runtime testing.

## Character assets

| Asset category | Verified source files | Status |
|---|---|---|
| Humanoid NPC rigs | None confirmed | Use Roblox character rigs or add a separately licensed/approved character asset |
| Civilian/merchant/guard models | None confirmed | Role appearance must be supplied by a verified rig plus project-approved clothing/accessories |
| Animal characters | None confirmed | Do not populate farms or streets with assumed animal models |

## Existing environmental props that can support NPC scenes

These are not character models and do not provide behaviour. They may be used by the Village Life & Economy and Medieval Architecture skills to create context around NPC locations.

| Exact source filename | Possible scene context |
|---|---|
| `EA03_Prop_Town_Bench_01a.glb` | Public waiting or gathering point |
| `EA03_Prop_Town_Bench_01b.glb` | Alternate seating |
| `EA03_Prop_Container_Barrel_01d.glb` | Merchant/storage backdrop |
| `EA03_Prop_Container_Crate_01a.glb` | Market or storage backdrop |
| `EA03_Prop_Container_Crate_02a.glb` | Market or storage backdrop |
| `EA03_Prop_Container_Crate_03a.glb` | Market or storage backdrop |
| `EA03_Prop_Tool_Basket_01.glb` | Work-area backdrop |
| `EA03_Prop_Tool_Pick_01a.glb` | Work-area visual prop |
| `EA03_Prop_Tool_Stump_02a.glb` | Work-area visual prop |

## Roblox-native implementation resources
The NPC system is primarily code and Roblox-native character infrastructure rather than imported GLB geometry:
- Humanoid and HumanoidRootPart-based character rigs.
- PathfindingService for route planning.
- CollectionService for role tags/registration.
- ServerScriptService for authoritative NPC lifecycle, schedule, state, and interaction services.
- ReplicatedStorage for shared definitions and remote interfaces, with all sensitive decisions validated on the server.
- AnimationController/Animator or Humanoid animation support for presentation.
- Workspace streaming and region-aware lifecycle management for large worlds.

These are implementation services, not imported assets. Confirm current API behaviour against the Roblox engine version used by the project.

## Before adding character packs
1. Inspect the committed FBX archive and any later asset uploads for actual character rigs.
2. Verify source licence and redistribution rights.
3. Check rig compatibility, skeleton hierarchy, animation support, scale, materials, and mobile rendering cost.
4. Add exact filenames and licence/source details here before using new imported character assets.

## Limitations
- No NPC, animal, animation, or dialogue runtime is included by this manifest.
- The environmental props listed above are contextual scenery only.
- Do not claim NPCs are implemented, animated, pathfinding, or playable until the relevant Roblox systems are built and tested.
