---
name: vegetation-ecology
description: Use when planning or implementing biome-specific trees, shrubs, grass, wetland plants, forest edges, vegetation density, and ecological transitions.
---

# Vegetation & Forest Ecology

## Purpose
Build believable, region-specific vegetation systems for the Medieval Open-World RPG. This skill owns forest composition, tree and undergrowth distribution, clearings, wetlands, grass cover, and ecological transitions. The approved world map and terrain remain authoritative.

## Authority and constraints
- Follow the approved world map, region boundaries, elevation, climate, watercourses, roads, and settlement footprints.
- Never invent new biomes or move major forest masses independently of approved geography.
- Use the canonical imported asset library and its manifest. Do not duplicate source archives or create guessed filenames.
- Treat the imported GLBs as source assets that require Studio inspection; do not assume pivots, scale, collisions, or materials are correct.
- Preserve the Slavic medieval visual direction. Avoid generic uniform tree grids, repeated obvious patterns, excessive foliage clutter, and low-value decorative scatter.
- Keep roads, paths, building plots, sightlines, spawn areas, and gameplay spaces clear according to the level-design plan.

## Verified source library
The inspected GLB archive contains 36 vegetation-related models: 7 tree models, 15 bush models, 8 SweetFlag wetland plants, 4 grass/trunk-ground-cover models, and 2 forester props. Exact paths and texture inventory are in `ASSET_MANIFEST.md`.

The inspected texture archive includes flower/grass textures and a shared color sheet. No dedicated tree-leaf texture set was confirmed in that archive. Do not invent additional texture dependencies.

## Ecological planning workflow
1. Read the approved map and region documentation before placing vegetation.
2. Derive vegetation profiles from region identity, elevation, moisture, exposure, and terrain material.
3. Define broad vegetation zones first: forest mass, woodland edge, scrub, meadow, wetland, alpine sparse cover, and managed settlement edge.
4. Set density, species/model mix, scale variation, spacing, and ground-cover rules per zone.
5. Protect road corridors, village approaches, building plots, combat arenas, navigation lanes, and important views.
6. Generate with deterministic seeds so the same inputs produce repeatable results.
7. Validate transitions at region borders and streaming-cell boundaries.

## Placement principles
- Use clustered, irregular distributions rather than uniform grids or independent random scatter.
- Vary spacing and canopy overlap according to the vegetation profile.
- Create readable forest edges with gradual density transitions and occasional clearings.
- Avoid trees intersecting roads, structures, cliffs, water crossings, or critical interaction points.
- Place wetland plants only where water and moisture conditions support them.
- Use grass and low plants as accents and coverage, not as a dense carpet everywhere.
- Use fallen-tree/forester props sparingly and only where they support the environment's story.
- Keep enough navigable gaps for player movement, visibility, NPC routes, and combat.

## Biome profiles
Create configurable profiles for:
- Temperate woodland and dense forest.
- Mixed forest edges and clearings.
- Grassland, meadow, and cultivated margins.
- Wetland and riverbank vegetation.
- Rocky highland and sparse alpine cover.
- Snow-region sparse vegetation where supported by the map.
- Settlement-managed vegetation and farm boundaries.

Profiles are rules, not permission to alter the approved biome map.

## Roblox implementation
- Build reusable placement modules driven by biome data and terrain queries.
- Use raycasts or terrain sampling to validate ground contact, slope, material, and water proximity.
- Keep model pivots consistent and correct orientation before bulk placement.
- Use CollectionService tags or equivalent metadata to classify vegetation for management and region/cell processing. Tags do not configure streaming by themselves; configure `StreamingEnabled` and model/region streaming behavior separately.
- Make generation idempotent: rerunning a build must update or replace its generated output rather than duplicate instances.
- Separate source asset metadata, placement rules, and generated instances.
- Respect StreamingEnabled and divide large vegetation systems into manageable region/cell batches.
- Do not rely on expensive per-frame scripts for static foliage.

## Mobile performance
- Reuse imported models and materials; avoid unnecessary unique meshes and material variants.
- Use distance-based density reduction, simplified distant representations, and selective LOD where appropriate.
- Keep collision only on trunks or objects that need gameplay collision; foliage collision should generally be disabled.
- Avoid excessive transparent foliage layers, particle effects, and high instance counts.
- Profile memory, draw calls, and frame time in Roblox Studio and on a representative low-end Android device. Never claim a performance target without testing.

## Required outputs
- Biome vegetation profile definitions.
- Exact asset-to-profile mapping linked to `ASSET_MANIFEST.md`.
- Deterministic placement configuration and protected-area rules.
- Region/cell generation modules with clear regeneration behavior.
- Validation report for terrain fit, navigation, visual density, streaming, and mobile performance.

## Quality gates
- Vegetation distribution matches approved geography and regional ecology.
- No obvious repeated grids, floating models, terrain penetration, or unexplained scale variation.
- Roads, settlements, gameplay spaces, and critical sightlines remain usable.
- Wetland plants and ground cover appear only in suitable environments.
- Asset paths and texture dependencies are verified against the source archives.
- Generated placement is deterministic and idempotent.
- Mobile impact is measured; untested performance is clearly marked.
