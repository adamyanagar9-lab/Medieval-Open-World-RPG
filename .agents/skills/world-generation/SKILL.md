---
name: world-generation
description: Generate and validate coherent, exploration-first geography for the medieval open-world Roblox RPG using Roblox Terrain and selective custom meshes.
---

# World Generation

## Purpose

Build a coherent, exploration-first medieval fantasy world whose geography reads as a connected continent. Generate geography before settlements, roads, landmarks, decoration, or quest content. Never invent or relocate approved world features.

## Mandatory references and authority

1. Treat the approved world map and the project's current world documentation as the source of truth.
2. Do not assume provisional region names, boundaries, coordinates, rivers, coastlines, islands, roads, or settlement locations are canon.
3. If the approved map is unavailable or ambiguous, stop before committing geographic decisions. Record the uncertainty and request the missing reference.
4. Preserve the project's Slavic medieval visual direction. Avoid generic low-poly styling and random asset scattering.
5. Use the hybrid architecture: Roblox Terrain for broad landforms and water bodies; selective custom meshes for distinctive formations and authored landmarks.

## Generation sequence

### 1. Read and measure the map

- Inspect the approved map at full resolution.
- Establish a consistent world coordinate system and scale.
- Trace the coastline, major watersheds, mountain systems, plains, forests, wetlands, deserts, and major elevation transitions.
- Mark region boundaries and settlement sites only where supported by the map or approved documentation.
- Record uncertain or obscured details instead of guessing.

### 2. Build macro geography

Create the continent as connected landforms, not a flat base with random bumps.

- Establish the primary landmass, peninsulas, bays, islands, and coastline silhouette.
- Form mountain systems as connected ranges with coherent spines, foothills, passes, and valleys.
- Shape broad plains, basins, plateaus, uplands, and lowlands around the mountain systems.
- Use watersheds and elevation to guide rivers. Rivers should have plausible headwaters, tributaries, confluences, gradients, and outlets.
- Place lakes and wetlands where terrain and drainage support them.
- Preserve navigable exploration corridors and readable transitions between regions.

### 3. Establish biome regions

- Distribute biomes according to latitude, elevation, moisture, drainage, and neighboring terrain.
- Blend biome boundaries through transitional belts rather than hard arbitrary borders.
- Keep snow and alpine rock at appropriate elevations; keep wetlands near low, water-rich ground; place arid terrain where the map supports it.
- Do not paint every region with one uniform material or scatter biome props before the landforms are approved.

### 4. Construct with the hybrid terrain system

**Roblox Terrain**
- Use native Terrain for broad ground surfaces, hills, foothills, valleys, plains, broad mountain massing, coastlines, and water.
- Use supported Terrain materials deliberately, matching surface material to slope, elevation, drainage, and biome.
- Prefer smooth, connected forms and natural transitions over repeated spherical mounds or isolated spikes.

**Custom meshes**
- Use meshes selectively for distinctive cliffs, overhangs, arches, signature peaks, rock formations, waterfalls, bridges, dams, harbours, and authored landmarks.
- Do not replace all terrain with meshes.
- Avoid overlapping broad ground surfaces, excessive unique materials, giant monolithic meshes, and decorative geometry with unnecessarily complex collision.
- Keep decorative meshes separate from gameplay collision where practical.

### 5. Integrate approved assets

- Use only assets whose source, license/permission, exact filename, file format, and import status have been verified.
- Prefer the approved EmaceArt Slavic Medieval Village pack for compatible settlement architecture and props.
- Do not invent model filenames or claim that an asset is present in the repository or Studio without checking.
- Maintain an asset manifest with: exact filename, extension, source, creator, license/permission evidence, texture dependencies, intended role, and verification/import status.
- If a needed asset is missing, label it as missing. Do not silently substitute unrelated packs or generated placeholder models.

## World composition rules

- Geography must communicate scale and direction from both ground level and elevated viewpoints.
- Use major ridgelines, valleys, rivers, coastlines, and forest masses to create recognizable regional identities.
- Preserve sightlines to important landmarks without making every landmark visible from everywhere.
- Create natural routes through passes, valleys, river crossings, and coastal approaches.
- Do not place towns, castles, roads, bridges, or points of interest until their locations are supported by the approved map or explicitly approved.
- Avoid repetitive terrain stamps, uniform slopes, disconnected mountain cones, implausible river climbs, abrupt biome seams, and arbitrary decorative clutter.

## Roblox engineering and mobile constraints

- Organize generated terrain and meshes into understandable region/chunk structures.
- Design for StreamingEnabled and sensible streaming boundaries.
- Reuse materials and meshes where possible; avoid unnecessary part and instance counts.
- Use simplified collision for decorative formations and complex landmarks.
- Keep scripts deterministic and repeatable; generation should not produce a different geography on every run unless explicitly requested.
- Make generation parameters configurable and document coordinate scale, height range, seed, and chunk dimensions.
- Do not claim a mobile frame rate or memory budget is met without testing on target devices, including low-end Android hardware.

## Quality gate

Do not mark a world-generation pass complete until all applicable checks pass:

- The landmass silhouette matches the approved map.
- Major mountain systems are connected and have believable ridges, foothills, passes, and valleys.
- Rivers follow plausible downhill drainage and connect to appropriate outlets.
- Biomes transition coherently and match terrain conditions.
- There are no obvious giant spherical hills, random spikes, flat filler continents, or repeated terrain stamps.
- Custom meshes are selective, well-integrated, and do not create broad overlapping ground.
- No unverified or unapproved assets have been introduced.
- Region boundaries and settlement placements remain faithful to approved references.
- Performance risks, streaming considerations, and untested assumptions are documented.

## Completion report

Report:
1. Geographic areas generated or changed.
2. Reference map and documentation used.
3. Terrain methods and custom meshes used.
4. Asset filenames and verification status.
5. Any uncertain or provisional decisions.
6. Known visual, collision, streaming, and mobile-performance risks.
7. Tests actually performed and tests still required.

Never claim Studio inspection, runtime testing, device testing, or successful asset import unless it was actually performed.
