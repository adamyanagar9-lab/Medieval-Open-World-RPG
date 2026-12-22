---
name: roads-infrastructure
description: Use when planning or building approved roads, paths, bridges, crossings, gates, docks, piers, and connected route infrastructure.
---

# Roads & Infrastructure

## Purpose
Design, assemble, and validate the connected transport and civic-infrastructure network for the Medieval Open-World RPG. Build readable, believable medieval routes between approved settlements, landmarks, resource areas, crossings, and points of interest while preserving the approved world map and Slavic medieval visual direction.

## Required context
For any road, path, crossing, bridge, dock, or settlement-access task:
- Load `.agents/skills/world-placement/SKILL.md` for geography, placement authority, manifests, and validation.
- Load `.agents/skills/environmental-level-design/SKILL.md` for settlement layout, composition, and environmental storytelling.
- Load `.agents/skills/world-environment-craft/SKILL.md` for terrain, water, and biome integration.
- Consult `ASSET_MANIFEST.md` in this skill before creating or requesting infrastructure meshes.
- Treat the approved world map and current world documentation as authoritative. Never invent or relocate major roads, crossings, ports, gates, or settlement connections.

## Design principles
- Plan the network before placing segments. Establish route endpoints, purpose, hierarchy, terrain profile, and destination links first.
- Use a clear hierarchy: primary inter-settlement routes, secondary regional roads, local village/town streets, and narrow footpaths/service tracks.
- Routes must connect to actual entrances, gates, bridges, docks, and destination spaces. Avoid roads that stop at walls, cliffs, water, or arbitrary map edges.
- Follow terrain contours where practical. Use switchbacks or longer traversable grades on steep slopes instead of abrupt inclines.
- Avoid perfectly straight roads across varied terrain, repetitive identical bends, excessive decorative clutter, and unexplained dead ends.
- Keep the medieval Slavic setting coherent: choose cobble, packed-earth, timber, plank, and muddy treatments according to location and use.
- Do not overbuild. Road width, edge treatment, props, fences, and lighting must preserve readable travel space and mobile performance.

## Network planning workflow
1. Read the approved map and identify only documented destinations and corridors.
2. Define route hierarchy, endpoints, approximate width bands, surface type, slope constraints, and crossing requirements.
3. Check terrain, rivers, marshes, forests, settlement plots, sightlines, and gameplay traversal before selecting a route.
4. Establish a continuous route centerline and grade profile. Validate that every segment aligns with the next and that the route remains walkable.
5. Select reusable road modules from the asset manifest. Use Roblox Terrain/materials for broad packed-earth tracks where imported meshes add no clear value.
6. Add shoulders, drainage ditches, verges, retaining edges, fences, gates, steps, and signs only where they support function or storytelling.
7. Build crossing structures as complete traversable interfaces. Where no suitable bridge asset exists, create a restrained Roblox-native or custom modular bridge only after checking the asset library and documenting the new asset.
8. Connect local streets to settlement entrances and public spaces without cutting through protected building footprints or blocking yards.
9. Validate the route in Studio at player scale, including approach, turning, slope, collision, and mobile readability.

## Roads and surfaces
- Use cobblestone modules selectively for durable town streets, market approaches, gate approaches, and high-use routes.
- Use muddy road-island pieces as localized transitions in wet ground; do not scatter them as generic decoration.
- Use wooden road pieces only where the setting and terrain justify a timber track or boardwalk.
- Use terrain materials for long rural paths and broad road beds; reserve meshes for distinctive modular sections, corners, edges, and transitions.
- Blend road edges into surrounding terrain. Avoid floating modules, visible gaps, z-fighting, abrupt material seams, and repeated identical patterns.
- Preserve drainage: roads should not create implausible dams across streams or direct runoff into buildings. Add culverts or small drainage details only when required by the actual terrain and water layout.

## Bridges, fords, docks, and stairs
- The current inspected GLB archive contains no dedicated bridge model. Do not claim a bridge asset exists. For a required crossing, first inspect all current project assets; if none fit, design a simple modular crossing with documented dimensions, supports, deck, railings, collision, and water clearance.
- Place crossings only on approved route/water intersections. Ensure both approaches meet the deck cleanly and are accessible at normal player movement speed.
- Use fords only where water depth, current, and gameplay permit; do not use them as substitutes for documented bridges.
- Use pier assets for dock and waterfront access, not as generic bridge spans.
- Use stairs and stepped platforms only where the grade requires them; provide a safe, legible transition at both ends.

## Fences, gates, and roadside details
- Use fence families to define property boundaries, livestock areas, gardens, defensive edges, and controlled access. Match fence type to the context.
- Align fence runs and end pieces; close gaps intentionally and avoid blocking roads or player routes.
- Gates must have sufficient approach and passage width. If interactive gates are later added, keep authoritative state and access checks on the server.
- Add signs, lamps, carts, posts, and other roadside props sparingly. Keep them outside the clear movement envelope and avoid repetitive prop spam.
- Do not fence every road. Use boundaries only when they communicate ownership, safety, livestock control, or settlement structure.

## Roblox implementation and performance
- Prefer reusable modules and data-driven route definitions over one-off scripts and duplicated geometry.
- Keep route data (waypoints, widths, surface, slope limits, destination IDs) separate from construction logic.
- Make generation deterministic and idempotent: rerunning a build must update the same route system rather than duplicate it.
- Use simple collision geometry and anchored static parts for non-interactive infrastructure where appropriate.
- Avoid one giant road mesh, excessive tiny segments, needless unions, dense roadside props, and high-cost transparent effects.
- Respect StreamingEnabled and region boundaries. Ensure adjacent streamed sections meet without visible or traversable gaps.
- Use server-authoritative interaction for gates or other gameplay objects; validate all client requests and rate-limit remote interactions.

## Required outputs
- A route-network plan tied to approved map references.
- A route/segment manifest listing IDs, endpoints, hierarchy, width, surface, and crossing type.
- An asset manifest entry for every imported source model used.
- Notes for bridges, fords, docks, stairs, gates, and any custom-built modules.
- Studio validation notes covering continuity, grade, collision, clearance, streaming seams, and mobile performance.

## Quality gates
- Every route has a documented purpose and valid endpoints.
- All major connections match approved geography; no invented map changes.
- Roads meet entrances and crossing decks without gaps or blocked approaches.
- Slopes, steps, widths, and collision are traversable at player scale.
- Materials and modules blend naturally into terrain and settlement architecture.
- Fences and props do not obstruct navigation or sightlines.
- No imported model floats, clips badly, or has broken orientation/scale.
- Performance choices are verified in Studio; do not claim mobile FPS or playtest success without an actual test.
