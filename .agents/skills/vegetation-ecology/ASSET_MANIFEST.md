# Vegetation & Forest Ecology Asset Manifest

Source archives committed at repository root:
- `glb.zip` — canonical inspected GLB model source.
- `FBX.zip` — alternate model source archive. Do not import both GLB and FBX copies of the same asset into the live place.
- `Texture.zip` — inspected shared texture archive.

The paths below are exact entries from `glb.zip` (archive directory `glb/`).

## Trees — 7

- `glb/EA03_Nature_Tree_01b.glb`
- `glb/EA03_Nature_Tree_02b.glb`
- `glb/EA03_Nature_Tree_02c.glb`
- `glb/EA03_Nature_Tree_03b.glb`
- `glb/EA03_Nature_Tree_03c.glb`
- `glb/EA03_Nature_Tree_05a.glb`
- `glb/EA03_Nature_Tree_06b.glb`

Use for forest canopy, woodland clusters, forest edges, and selected landmark trees after scale and silhouette review.

## Bushes — 15

- `glb/EA03_Nature_Bush_01a.glb`
- `glb/EA03_Nature_Bush_01b.glb`
- `glb/EA03_Nature_Bush_01c.glb`
- `glb/EA03_Nature_Bush_01d.glb`
- `glb/EA03_Nature_Bush_02a.glb`
- `glb/EA03_Nature_Bush_02b.glb`
- `glb/EA03_Nature_Bush_03a.glb`
- `glb/EA03_Nature_Bush_03b.glb`
- `glb/EA03_Nature_Bush_03c.glb`
- `glb/EA03_Nature_Bush_03d.glb`
- `glb/EA03_Nature_Bush_04a.glb`
- `glb/EA03_Nature_Bush_05a.glb`
- `glb/EA03_Nature_Bush_05b.glb`
- `glb/EA03_Nature_Bush_Flat_03d.glb`
- `glb/EA03_Nature_Bush_Flat_03e.glb`

Use for woodland understory, forest margins, scrub, and selected ground-level clusters. Flat variants should be checked for intended use and visibility.

## Wetland plants — 8

- `glb/EA03_Nature_SweetFlag_01a.glb`
- `glb/EA03_Nature_SweetFlag_01b.glb`
- `glb/EA03_Nature_SweetFlag_01c.glb`
- `glb/EA03_Nature_SweetFlag_01d.glb`
- `glb/EA03_Nature_SweetFlag_01e.glb`
- `glb/EA03_Nature_SweetFlag_02a.glb`
- `glb/EA03_Nature_SweetFlag_02c.glb`
- `glb/EA03_Nature_SweetFlag_02d.glb`

Use selectively in marshes, wet banks, and shallow-water margins where the approved map and terrain support them.

## Grass and trunk ground cover — 4

- `glb/EA03_Plant_Grass_01c.glb`
- `glb/EA03_Plant_Grass_01d.glb`
- `glb/EA03_Plant_Grass_01e.glb`
- `glb/EA03_Nature_TrunkPlant_01a.glb`

Use as controlled ground-cover accents and around suitable tree bases. Do not blanket every terrain surface.

## Forester props — 2

- `glb/EA03_Prop_Forester_CutOutTrees_03.glb`
- `glb/EA03_Prop_Forester_wooden_01d.glb`

Use as sparse forest-management/storytelling details after inspection. These are props, not substitutes for the tree library.

## Verified texture archive inventory

Exact entries in `Texture.zip`:
- `Texture/EA02_LPNP-Slavika_Colorsheet_v1.png`
- `Texture/Flower_Grass.png`
- `Texture/Flower_Grass_NM.png`
- `Texture/Grass_Texture.png`
- `Texture/Grass_Texture.psd`

The archive also contains the matching `.meta` files for those five entries. Use the color sheet as a shared palette reference and evaluate the flower/grass maps for compatible ground-cover materials. The archive inventory did not identify a dedicated tree-leaf texture set.

## Roblox-native systems (not imported assets)

- Terrain materials and terrain sampling for grass, rock, mud, snow, and ground suitability.
- Raycasts and spatial queries for slope, ground contact, water proximity, and obstacle checks.
- ModuleScripts/configuration data for biome profiles, deterministic placement, exclusion zones, and regeneration.
- CollectionService tags or equivalent metadata for classifying generated vegetation.

## Import checks

- Verify model scale, pivot, orientation, mesh count, material assignments, and collision in Studio.
- Check whether any textures are embedded in the GLB before adding external dependencies.
- Preserve source archives; document optimized derivatives and their source model.
- Do not add unverified filenames or claim an asset has been imported into the game merely because it exists in the archive.
