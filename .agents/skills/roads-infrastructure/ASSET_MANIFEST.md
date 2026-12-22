# Roads & Infrastructure — Asset Manifest

## Source and selection
- Canonical source archive: repository-root `glb.zip`.
- Inspected archive: 225 GLB models.
- Paths below are exact model filenames inside the archive's `glb/` directory; preserve spelling and capitalization.
- Import one chosen source format per model. Do not import matching GLB and FBX duplicates into the same live place.
- This list records available source assets, not proof that they have been imported into Roblox Studio or tested in-game.

## Road surfaces and road modules

| Exact source file | Intended role |
|---|---|
| `EA03_Env_RoadIslandMud_01a.glb` | Muddy road-island transition |
| `EA03_Env_RoadIslandMud_01b.glb` | Alternate muddy road-island transition |
| `EA03_Env_Road_Wooden_01d.glb` | Timber road or boardwalk section |
| `EA03_Environment_RoadIsland_08.glb` | Road-island segment |
| `EA03_Environment_RoadIsland_08a.glb` | Road-island variant |
| `EA03_Environment_RoadIsland_09.glb` | Road-island segment |
| `EA03_Environment_RoadIsland_09a.glb` | Road-island variant |
| `EA03_Environment_RoadSide.glb` | Roadside/edge treatment; inspect pivot and scale |
| `EA03_Environment_Road_Cobble_01a.glb` | Cobblestone road section |
| `EA03_Environment_Road_Cobble_01b.glb` | Cobblestone road variant |
| `EA03_Environment_Road_Cobble_Corner_01a.glb` | Cobblestone corner transition |
| `EA03_Environment_Road_Cobble_Staris_01b.glb` | Cobblestone stair module; source filename contains the spelling “Staris” |

## Fences, walls, and gates

| Exact source file | Intended role |
|---|---|
| `EA03_Fence_Cobble_01a.glb` | Stone/cobble boundary section |
| `EA03_Fence_Cobble_01b.glb` | Stone/cobble boundary variant |
| `EA03_Fence_Cobble_End_01a.glb` | Stone fence end cap |
| `EA03_Fence_Plank_02a.glb` | Timber plank fence |
| `EA03_Fence_Plank_02b.glb` | Timber plank fence variant |
| `EA03_Fence_Plank_02c.glb` | Timber plank fence variant |
| `EA03_Fence_Plank_02d.glb` | Timber plank fence variant |
| `EA03_Fence_RockGate_01a.glb` | Rock/stone gate |
| `EA03_Fence_SolidBeam_End_01a.glb` | Solid-beam fence end |
| `EA03_Fence_VegetablePatch_02a.glb` | Garden/vegetable plot boundary |
| `EA03_Fence_WallGate_01a.glb` | Wall gate |
| `EA03_Fence_Wall_01b.glb` | Wall section |
| `EA03_Fence_Wall_01d.glb` | Wall section variant |
| `EA03_Fence_Withy_Seam_02a.glb` | Woven/withe fence section |
| `EA03_Fence_rockDesk_01g.glb` | Rock-desk fence module; inspect intended orientation |
| `EA03_Fence_rockDesk_End_01a.glb` | Rock-desk fence end module |
| `EA03_Village_Fence_01a.glb` | Village boundary fence |

## Waterfront access, steps, and platforms

| Exact source file | Intended role |
|---|---|
| `EA03_Prop_Pier_03d.glb` | Pier/dock module |
| `EA03_Prop_Pier_04c.glb` | Pier/dock variant |
| `EA03_Step_01b.glb` | Step/level transition |
| `EA03_Village_platform_01a.glb` | Village platform |
| `EA03_Village_step_platform_Stair_R_03a.glb` | Stepped platform/stair transition |

## Archive findings and limitations
- 34 exact GLB files are listed above.
- No dedicated bridge model was found in the inspected 225-model GLB archive. Build a bridge only when the approved route map requires a crossing and no suitable project asset exists.
- The archive also contains hut wall pieces; they are excluded because they belong to the Medieval Architecture skill, not the road-network asset set.
- The archive scan is limited to the committed GLB archive. Re-check the FBX archive and any later asset additions before commissioning new infrastructure models.
- Model roles are intended uses inferred from filenames and must be confirmed by inspecting geometry, pivots, dimensions, textures, and collision in Studio before production placement.
