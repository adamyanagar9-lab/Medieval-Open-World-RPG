# Water Systems Asset Manifest

Canonical source archives at repository root:
- `glb.zip` — imported model source library.
- `FBX.zip` — alternate model source library. Do not import a duplicate GLB and FBX copy of the same model into the live place.
- `Texture.zip` — shared texture source archive.

## Verified water and water-interface assets

| Exact source model | Format | Intended use | Notes |
|---|---|---|---|
| `EA03_Environment_RiverStraight_01f_R.glb` | GLB | River segment / river-edge composition | Verify orientation, scale, and whether the mesh includes a water surface before use. |
| `EA03_Environment_RiverStraight_01g.glb` | GLB | River segment / river-edge composition | Modular source asset; inspect pivot and connection edges in Studio. |
| `EA03_Environment_RiverStraight_02a.glb` | GLB | River segment / river-edge composition | Modular source asset; do not assume it is a complete river system. |
| `EA03_Environment_RiverStraight_02b.glb` | GLB | River segment / river-edge composition | Modular source asset; test joins with adjacent pieces. |
| `EA03_Environment_Mud_04b.glb` | GLB | Muddy bank / wetland transition | Terrain and water remain responsible for the broad wetland surface. |
| `EA03_Prop_Pier_03d.glb` | GLB | Dock / river or shoreline access | Use only where the approved map supports a dock or landing. |
| `EA03_Prop_Pier_04c.glb` | GLB | Dock / river or shoreline access | Check waterline, collision, and shoreline connection in Studio. |

## Roblox-native systems (not imported assets)

- Terrain water for broad rivers, lakes, marshes, and coastal water.
- Terrain materials for riverbanks, beds, mud, sand, and shore transitions.
- Attachments, ParticleEmitters, Beams, and Sound for optional waterfall spray, foam, and ambience.
- Scripts/modules for flow direction, waterway metadata, reusable segments, and gameplay boundaries.

## Texture audit

The verified `Texture.zip` inventory contains:
- `Texture/EA02_LPNP-Slavika_Colorsheet_v1.png`
- `Texture/Flower_Grass.png`
- `Texture/Flower_Grass_NM.png`
- `Texture/Grass_Texture.png`
- `Texture/Grass_Texture.psd`
- Their corresponding `.meta` files.

No dedicated water texture was identified in that verified archive inventory. Do not label the grass or color-sheet textures as water textures.

## Import and validation rules

- Prefer one source format per model; GLB is the listed canonical reference above.
- Inspect each model in Studio before final placement. Confirm dimensions, pivot, orientation, material assignments, transparency, and collision.
- Keep the original archive as source-of-truth; generated or optimized derivatives must be documented separately.
- If an asset is not listed above, verify its exact archive filename before adding it to this manifest.
