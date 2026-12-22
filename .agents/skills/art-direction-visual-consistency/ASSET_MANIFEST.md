# Art Direction & Visual Consistency — Asset Manifest

This manifest records exact existing source assets identified in the repository's committed archives/manifests. It is a reference list, not proof of Roblox Studio import or runtime readiness.

## Palette and surface references
- `Texture/EA02_LPNP-Slavika_Colorsheet_v1.png` — shared color-sheet reference.
- `Texture/Grass_Texture.png` — grass/ground surface reference.
- `Texture/Flower_Grass.png` — flowering grass/ground-cover reference.
- `Texture/Flower_Grass_NM.png` — normal-map companion for Flower_Grass.
- `Texture/Grass_Texture.psd` — editable source counterpart; do not assume runtime use.

## Vegetation silhouette and composition references
- `EA03_Nature_Tree_02b.glb` — tree form reference.
- `EA03_Nature_Bush_03a.glb` — bush/ground-level foliage reference.

## Usage constraints
- Use the palette sheet to guide consistent choices; do not assume it is a runtime material.
- Verify texture color space, tiling, normal-map configuration, and import settings in Studio before claiming correct rendering.
- The listed GLBs are visual references from the source archive. Confirm scale, materials, mesh quality, and import behavior in Studio before production placement.
- These references do not constitute a complete art pack or a verified visual benchmark.
