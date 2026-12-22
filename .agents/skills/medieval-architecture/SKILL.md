---
name: medieval-architecture
description: Design, assemble, furnish, and validate Slavic-medieval village and town architecture using the repository's exact GLB assets and Roblox-native construction.
---

# Medieval Architecture & Settlements

## Purpose
Build coherent, believable medieval settlements that fit the approved world map and the project's Slavic medieval visual direction. Treat the approved map and existing world-planning documents as authoritative: never invent or relocate kingdoms, towns, villages, roads, rivers, coastlines, or landmarks.

## Required workflow
1. Read the root `AGENTS.md` and relevant world/map documentation before placing any settlement. Follow the required world-placement, environmental-level-design, and world-environment-craft skills for world work.
2. Confirm the settlement's approved location, footprint, access routes, terrain constraints, nearby water, biome, and intended role. If a fact is not established, flag it rather than silently making it canon.
3. Inspect the exact source models in `glb.zip` and this skill's `ASSET_MANIFEST.md`. The manifest is an inventory and selection guide, not a claim that every model is a complete building.
4. Block out settlement structure first: plots, public space, main paths, service lanes, yards, building orientation, and sightlines. Keep circulation legible and terrain-aware.
5. Assemble buildings from compatible hut modules only after checking dimensions, pivots, attachment edges, material continuity, and roof fit. Do not assume similarly named pieces snap together without measurement.
6. Use complete outbuildings and administrative models only for roles their geometry supports. Do not present a shed, hovel, roof module, or administrative asset as a full modular house kit.
7. Furnish interiors sparsely and purposefully. Keep doors, walkways, work areas, and interaction zones clear. Reuse props; avoid clutter and unsupported furniture assumptions.
8. Design village and town layouts as distinct settlement scales. Villages need readable household plots, yards, productive/work areas, and coherent paths. Towns need stronger public-space and district hierarchy, but only where supported by approved world planning.
9. Use fences, walls, gates, platforms, stairs, balconies, and props to define boundaries and circulation. Never block approved roads, bridges, waterways, or required access.
10. Validate every assembled structure in Roblox Studio: scale, orientation, pivots, collision, walkability, door clearance, roof leaks/gaps, terrain intersection, and mobile rendering cost.

## Architectural rules
- Preserve the grounded Slavic medieval style; avoid generic fantasy castles or unrelated architectural language.
- Use a restrained family of building proportions, roof pitches, wall finishes, and timber/stone treatments.
- Give plots a believable relationship to paths and terrain; avoid evenly spaced asset grids and random scattering.
- Keep building footprints and foundations fitted to slopes. Do not bury entrances or float foundations.
- Keep interiors navigable and readable. Decorative props must not obstruct player movement or interaction.
- Treat source GLBs as reusable inputs. Do not modify or overwrite the original archives.
- Use the exact source filename, including unusual spelling, spaces, punctuation, and suffixes.
- The administrative building asset filename contains a space before `_01a`; preserve it exactly.
- Do not assume a dedicated chair, window, or complete interior set exists; the manifest records only verified files.
- Do not duplicate GLB and FBX versions of the same asset in the live place. Choose one source format per model.
- Prefer reusable building prefabs and shared materials. Keep collision simple and use lower-detail collision where appropriate.
- Apply streaming and mobile-performance practices from the project's existing skills. Avoid excessive unique meshes, unnecessary interior detail, and high-cost transparent effects.

## Settlement layout sequence
1. Approved site and terrain fit.
2. Main circulation and public-space blockout.
3. Plot boundaries and building footprints.
4. Primary structures and rooflines.
5. Outbuildings, yards, fences, gates, and service spaces.
6. Interior furnishing and small props.
7. Lighting, signage, environmental dressing, and final polish.
8. Studio validation and low-end Android review.

## Required deliverables for settlement work
- Site reference and approved-map source.
- Settlement layout/plot plan with paths and public spaces.
- Exact asset usage list linked to source filenames.
- Building assembly notes for modular structures.
- Collision, scale, and mobile-performance validation notes.
- Explicit list of unresolved assumptions or missing asset types.

## Completion gates
A settlement is not complete until its placement matches approved geography, circulation is traversable, buildings fit the terrain, structures use verified assets, interiors remain navigable, collisions are correct, and performance has been checked in Studio. Never claim Studio import or testing unless it was actually performed.
