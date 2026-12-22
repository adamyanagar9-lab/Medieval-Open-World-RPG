# Hybrid Terrain Implementation Specification

Status: implementation plan; not Studio-tested.

## Architecture decision

Use Roblox Terrain for broad natural ground and water bodies where its appearance and performance are appropriate. Use custom meshes selectively for authored silhouettes and landmarks. Do not use custom meshes as a replacement for every terrain voxel.

### Roblox Terrain responsibilities

- Broad landmass and coastline ground.
- Rolling hills, plains, valleys and foothills.
- Large mountain massing and terrain elevation transitions.
- Broad snow, grass, rock, sand and mud surfaces.
- Lakes, marsh basins and broad water features where Terrain water is suitable.

### Custom mesh responsibilities

- Distinctive cliff faces, arches and overhangs that Terrain cannot shape cleanly.
- Selected mountain peaks and rock formations where silhouette quality materially improves.
- Authored waterfalls, bridges, dams, harbour structures and landmark formations.
- Modular architecture and decorative set pieces.
- Special authored terrain transitions only when they outperform a Terrain solution.

### Avoid

- One mesh per tiny terrain detail.
- Excessive unions or indiscriminate mesh combining.
- Duplicating broad ground geometry with overlapping meshes.
- Using detailed visual meshes as complex collision by default.
- Thousands of unique materials or texture variants.
- Generating a huge world in one unbounded script execution.

## Roblox implementation layout

Proposed organisation; inspect the existing place and repository before creating or moving anything.

```text
Workspace
└── World
    ├── TerrainFeatures
    ├── WaterFeatures
    ├── CustomLandforms
    ├── RoadsAndBridges
    ├── Regions
    ├── Settlements
    └── Landmarks

ServerStorage
└── WorldAssets
    ├── TerrainMeshes
    ├── Architecture
    ├── Environment
    └── Props

ServerScriptService
└── WorldSystems
    ├── WorldBootstrap
    ├── TerrainGenerator
    ├── FeaturePlacement
    ├── RegionRegistry
    └── Validation

ReplicatedStorage
└── WorldData
    ├── WorldConfig
    ├── RegionDefinitions
    ├── RiverDefinitions
    ├── RoadDefinitions
    └── SettlementDefinitions
```

This is a target logical layout, not permission to overwrite existing project systems. Adapt it to the actual place hierarchy.

## Data-first generation

Keep map facts in configuration modules or data files:
- World bounds and coordinate transform.
- Region IDs, names, normalized polygons and elevation bands.
- Terrain material zones and biome transitions.
- River sources, control points, widths, tributaries and outlets.
- Road routes, classifications and widths.
- Settlement site anchors, orientation constraints and exclusion zones.
- Mesh feature references, scale ranges and collision policy.
- Deterministic seeds and generator version.

Generator code should read data rather than hard-code the entire map. Separate planning coordinates from Roblox world coordinates using one documented transform.

## Generation stages

1. **Preflight:** inspect existing place hierarchy, asset catalogue, mesh import status, Studio/MCP capabilities and current scripts. Never assume assets are already imported.
2. **Coordinate frame:** establish origin, north direction, planning bounds, world bounds and scale conversion.
3. **Terrain base:** generate landmass, coastlines, broad elevation and biome masses.
4. **Hydrology:** carve/shape river valleys and basins; create connected river routes from source to outlet; validate banks and crossings.
5. **Terrain refinement:** add foothills, ridges, passes, cliffs and local terrain transitions.
6. **Custom features:** place only selected authored meshes; verify scale, pivot, normals, texture paths and collision.
7. **Road network:** place main routes, regional roads and trails after terrain/hydrology are stable.
8. **Settlement pads and sites:** define buildable areas and terrain fit; do not fully decorate settlements yet.
9. **Validation:** check boundaries, slopes, river continuity, road connectivity, spawn safety, collision, streaming and mobile performance.
10. **Studio review:** inspect from ground level and aerial views; revise before mass detailing.

## Performance and mobile constraints

- Prefer broad Terrain for continuous landscapes.
- Reuse identical mesh assets and materials where possible.
- Use instancing/reuse patterns rather than cloning unique variants unnecessarily.
- Use simple collision for decorative meshes; retain accurate collision only where gameplay requires it.
- Keep doors, gates, lifts, moving bridges and other interactive parts separate.
- Consider streaming regions and spatial organisation, but tune streaming after testing the actual world.
- Avoid giant single meshes that prevent useful visibility/streaming granularity.
- Avoid excessive transparent foliage and overlapping surfaces.
- Profile memory, rendering and physics on a lower-end Android device throughout development.
- Do not promise a fixed frame rate without device testing.

## Required validation gates

### Static/data checks
- All feature IDs unique.
- Every feature references a valid region.
- Every river has a valid source and outlet.
- Road endpoints resolve to valid sites or junctions.
- Mesh asset references exist.
- Coordinates remain inside world bounds.
- Procedural generation is deterministic for a fixed seed/version.

### Studio checks
- Terrain is continuous and traversable where intended.
- No unintended floating or buried mesh features.
- River surfaces meet terrain banks without visible gaps.
- Bridges meet both banks and have usable collision.
- Roads have acceptable grades and connect.
- Spawn points are safe and reachable.
- Streaming does not hide nearby critical navigation landmarks.
- Mobile performance is measured, not guessed.

## Rollback and repeatability

- Build in named, versioned stages.
- Keep source data separate from generated instances.
- Use stable IDs and a generator version.
- Make generation idempotent: rerunning a stage updates/replaces only its own generated folder.
- Never clear all of Workspace or delete unrelated place content.
- Save a checkpoint before large generation runs.
- Log counts, warnings, elapsed time and validation failures.

## Current limitations

This specification cannot generate or verify a Roblox place by itself. Actual terrain generation, asset import validation and playtesting require an accessible Roblox Studio session and a compatible place-editing workflow. Mark work as planned until those actions are observed.
