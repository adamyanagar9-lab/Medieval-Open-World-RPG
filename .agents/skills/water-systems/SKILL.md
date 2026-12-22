---
name: water-systems
description: Use when planning, building, or validating approved Roblox rivers, lakes, marshes, shorelines, waterfalls, and water crossings.
---

# Water Systems

## Purpose
Design, generate, integrate, and validate rivers, lakes, marshes, shorelines, waterfalls, and other freshwater/coastal features for the Medieval Open-World RPG. Preserve the approved world map and regional geography as the source of truth.

## Authority and constraints
- Never invent or relocate major rivers, lakes, coastlines, harbours, or settlement-water relationships. Follow the approved map and current world documentation.
- Use Roblox Terrain water for broad, continuous water bodies where practical. Use meshes only for selected banks, riverbed features, waterfalls, piers, and distinctive landmarks.
- Do not assume an imported asset is a complete river or waterfall system. Treat modular pieces as components until assembled and tested in Studio.
- Do not create broad opaque ground meshes over Terrain water or leave visible gaps between water segments.
- Keep the Slavic medieval visual language and naturalistic scale. Avoid uniform-width rivers, repeated identical bends, decorative clutter, and excessive particles.

## Asset library
Use the canonical imported library in the repository. The exact verified source files are listed in `ASSET_MANIFEST.md`. Do not duplicate source archives or invent filenames. The GLB and FBX archives are source formats; choose one import path per asset and avoid importing both copies into the live place.

## System design
1. Read the approved map and identify the actual water routes, catchments, coastlines, wetlands, crossings, and settlement interfaces.
2. Establish a waterway hierarchy: major rivers, tributaries, streams, lakes, marshes, ponds, and coastal water.
3. Define flow direction and drainage continuity before detailing banks. Rivers should connect plausibly through elevation changes and should not abruptly terminate without a documented reason.
4. Use Terrain water for broad surfaces and connected water volumes. Keep water surfaces aligned across region boundaries and streaming cells.
5. Shape banks with terrain materials and selective imported rocks, mud, sand, vegetation, and pier assets. Keep walkable edges readable and avoid abrupt vertical seams.
6. Use custom meshes or Roblox-native effects only where they add clear value: waterfall lips, spray, foam accents, rapids, shoreline transitions, and small water details.
7. Build bridges, fords, docks, and piers as gameplay interfaces. Preserve navigation clearance and ensure crossings connect to the road network defined by the approved map.
8. Use attachments, emitters, beams, and sound sparingly. Effects must scale with the feature and remain readable on low-end mobile devices.

## Waterfall and flow treatment
- Create waterfalls only where the approved elevation profile supports a real drop.
- Separate the static water geometry from animated spray/foam effects so effects can be disabled or reduced independently.
- Avoid excessive transparent layers, large particle counts, and high-cost real-time reflections.
- Keep flow direction visually consistent across bends, rapids, and transitions.

## Roblox implementation
- Prefer Terrain water for large rivers, lakes, marshes, and ocean surfaces.
- Use Roblox Terrain APIs and materials for banks and beds; use reusable modules for repeated river segments and shoreline transitions.
- Keep scripts deterministic and configurable. Separate data (route, width, depth, flow direction, biome profile) from construction logic.
- Make generation idempotent: rerunning a build should update the same generated system rather than duplicate it.
- Respect StreamingEnabled and region boundaries; avoid a single enormous water mesh or one script that owns the entire world.
- Provide collision only where required for gameplay. Test swimming, wading, boats if implemented, and shoreline transitions in Studio.

## Mobile performance
- Limit transparent overdraw, particle density, animated textures, and unnecessary lights.
- Reuse materials and modular assets. Use simplified collision and distance-based effect reduction.
- Ensure water remains visually coherent at low graphics settings and on low-memory Android devices.
- Never claim a frame-rate target without an actual device test.

## Required outputs
- Waterway layout tied to approved map references.
- Reusable river/lake/marsh/shoreline construction modules.
- Asset manifest references for every imported source asset used.
- Gameplay interface notes for crossings, docks, and swimming boundaries.
- Studio validation notes covering continuity, terrain seams, collision, streaming, and mobile performance.

## Quality gates
- All major water features match approved geography.
- Flow and drainage are continuous and terrain-aware.
- No visible seams, floating banks, unexplained water terminations, or broken crossings.
- Imported assets have correct scale, orientation, materials, and collision.
- Effects are optional/reducible and perform acceptably on mobile.
- Water gameplay is tested in Roblox Studio; untested behavior is clearly marked.
