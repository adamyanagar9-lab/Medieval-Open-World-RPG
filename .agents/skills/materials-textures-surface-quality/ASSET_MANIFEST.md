# Materials, Textures & Surface Quality — Asset Manifest

This list records exact source assets identified in the committed archives and existing manifests. It does not prove import status, UV compatibility, or correct runtime configuration.

## Texture sources
- `Texture/EA02_LPNP-Slavika_Colorsheet_v1.png` — palette reference.
- `Texture/Grass_Texture.png` — grass/ground texture source.
- `Texture/Grass_Texture.psd` — editable source counterpart; not assumed to be a runtime texture.
- `Texture/Flower_Grass.png` — flowering grass/ground-cover texture.
- `Texture/Flower_Grass_NM.png` — normal-map companion for Flower_Grass.

## Model surface references
- `EA03_Environment_Road_Cobble_01a.glb` — cobblestone road reference.
- `EA03_Environment_Road_Cobble_01b.glb` — cobblestone road variation.
- `EA03_Fence_Wall_01b.glb` — wall/stone construction reference.
- `EA03_Nature_Tree_02b.glb` — vegetation material reference.
- `EA03_Nature_Bush_03a.glb` — vegetation material reference.

## Explicit limitations
- No dedicated complete wood, stone, mud, roof, or metal PBR texture set has been confirmed in the inspected texture archive.
- Do not claim the listed GLBs use a particular shader, map, or material without inspecting the actual imported asset.
- Do not infer roughness, metallic, height, or ambient-occlusion maps from filenames alone.
- Verify UVs, color-space handling, normal-map configuration, tiling, and SurfaceAppearance behavior in Roblox Studio before production use.
- Where no suitable texture exists, use an appropriate Roblox built-in material or create a documented original texture; do not invent source filenames.
