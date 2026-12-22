---
name: terrain-engineering
description: Engineer believable, connected Roblox Terrain landforms and material transitions for the medieval open-world RPG.
---

# Terrain Engineering

## Purpose

Create natural, readable and performant terrain using Roblox Terrain. Terrain must form coherent landforms rather than a flat base decorated with random bumps. This skill complements World Generation: follow the approved map and macro-geography plan; do not independently redesign the continent.

## Authority and inputs

- Read the approved map, world blueprint, region layout, and World Generation skill before editing.
- Treat approved references as authoritative. Do not invent mountain positions, valley directions, river paths, coastlines, region borders, or settlement sites.
- Use the project's selected hybrid approach: Roblox Terrain for broad landforms; selective meshes for distinctive cliffs, overhangs, arches, signature formations, and authored landmarks.
- If the required reference or terrain parameters are missing, document the uncertainty and avoid irreversible geographic decisions.

## Terrain construction workflow

### 1. Establish scale and parameters

- Confirm world coordinate scale, terrain bounds, vertical range, voxel resolution, region/chunk dimensions, and deterministic generation seed.
- Keep parameters configurable rather than scattering magic numbers through scripts.
- Record the parameters used so a terrain pass can be reproduced.
- Inspect existing terrain before writing; do not overwrite unrelated approved areas.

### 2. Create connected mountain systems

- Build mountain ranges from continuous spines and linked massifs, not isolated spherical mounds.
- Vary peak height, spacing, slope, and ridge direction while preserving the larger range structure.
- Create foothills that gradually transition into surrounding uplands and plains.
- Add passes and saddles where the approved geography supports routes through the range.
- Use erosion-inspired branching ridges and drainage valleys; avoid uniformly radial or repetitive shapes.
- Reserve selective custom meshes for formations that native Terrain cannot represent convincingly.

### 3. Shape ridges, cliffs and slopes

- Make ridge lines continuous and readable from both ground and aerial views.
- Vary slope profiles; avoid identical triangular mountains and abrupt vertical walls everywhere.
- Use native Terrain for broad slopes and massing.
- Use custom cliff meshes only for intentional overhangs, arches, narrow dramatic faces, or distinctive silhouettes.
- Ensure mesh-to-terrain transitions are embedded cleanly and do not expose gaps or floating edges.

### 4. Form valleys, hills and plateaus

- Shape valleys as connected low corridors between higher landforms.
- Use broad valley floors where travel, rivers, or settlement approaches are supported by the map.
- Create rolling hills with overlapping, smoothly blended landforms rather than repeated identical bumps.
- Form plateaus and uplands with believable edge transitions and drainage.
- Avoid sudden height discontinuities unless they are intentional cliffs or engineered cuts.

### 5. Apply terrain materials

Use supported Enum.Material values and verify availability in the target Studio version before relying on a material.

- Match grass, ground, rock, slate, sand, mud, snow, and water to biome, slope, elevation, and drainage.
- Keep rock exposed on steep or high surfaces where appropriate.
- Use snow according to elevation and climate, not as arbitrary decoration.
- Blend material boundaries; avoid checkerboard noise, random speckles, and uniform single-material regions.
- Do not assume every material enum is supported in every target engine version without checking.

### 6. Use Terrain APIs carefully

Relevant native APIs include Workspace.Terrain, FillBlock(), FillBall(), FillRegion(), ReadVoxels(), and WriteVoxels().

- For `ReadVoxels()` and `WriteVoxels()`, use Roblox Terrain's 4-stud voxel resolution and ensure the Region3 bounds align to the 4-stud voxel grid; validate the returned/written array dimensions against the region. Confirm the current API signature in the target Studio version before writing.
- Choose the API that matches the operation and understand its voxel alignment and region requirements.
- Use FillBall() only for intentional rounded forms or controlled sub-operations; never build an entire mountain range from repeated visible spheres.
- Validate region bounds and voxel dimensions before WriteVoxels().
- Preserve existing terrain outside the intended edit bounds.
- Avoid unnecessarily frequent small writes when a planned batch operation is safer and more efficient.
- Handle water and material occupancy deliberately; do not create accidental cavities, leaks, or filled-in river channels.

## Visual rejection rules

Reject and revise terrain that contains:

- Giant spherical hills or obvious stacked balls.
- Isolated mountain cones where a connected range is required.
- Random spikes, noisy bumps, or repeated stamp patterns.
- Flat filler land with superficial texture changes.
- Uniform slopes or identical mountain silhouettes.
- Abrupt biome/material seams without a geographic reason.
- Unplanned holes, floating mesh edges, exposed gaps, or terrain intersections.
- Rivers or valleys that climb implausibly or terminate without a supported outlet.
- Cliffs that block all reasonable travel routes without map support.

## Hybrid mesh integration

- Use native Terrain for the main volume and broad transitions.
- Use meshes only where they add a clear silhouette or shape that Terrain cannot achieve cleanly.
- Keep decorative mesh collision simple or disabled when it does not need to be traversable.
- Ensure important walkable surfaces have deliberate collision and safe transitions.
- Avoid broad overlapping ground meshes, excessive material variants, and giant single meshes.
- Track each external mesh by exact filename, source, creator, license/permission evidence, texture dependencies, and import status. Never invent asset names.

## Performance and streaming

- Partition work into understandable geographic regions or chunks.
- Consider StreamingEnabled and ensure important terrain does not depend on one enormous monolithic model.
- Avoid excessive instance counts and unnecessary high-frequency geometry.
- Reuse meshes and materials when appropriate.
- Keep scripts deterministic, configurable, and safe to rerun.
- Do not claim a target frame rate or memory budget without testing in Studio and on representative low-end Android hardware.

## Quality checks

Before marking a terrain task complete:

1. Compare the result with the approved map and macro-geography.
2. Inspect the terrain from aerial, mid-distance, and player-height viewpoints.
3. Confirm mountain ridges connect and foothills transition naturally.
4. Confirm valleys and passes are readable and geographically plausible.
5. Check material distribution against slope, elevation, biome, and drainage.
6. Inspect mesh-to-terrain joins, collision, holes, and unintended overlaps.
7. Check edit boundaries to ensure unrelated terrain was preserved.
8. Record performance and streaming risks, and distinguish tested results from assumptions.

## Completion report

Report:
- Regions and exact bounds changed.
- Coordinate scale, height range, voxel resolution, seed, and chunk parameters.
- APIs and materials used.
- Any custom mesh filenames and their verification/import status.
- Visual defects found and whether they were corrected.
- Collision, streaming, and mobile-performance risks.
- Tests actually performed and tests still required.

Never claim Studio inspection, runtime testing, device testing, or successful import unless it was actually performed.
