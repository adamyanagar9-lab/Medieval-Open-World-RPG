---
name: environmental-level-design
description: Use when designing the visual composition, architecture layout, settlement structure, prop dressing, environmental storytelling, and creative placement of medieval world assets in the Roblox RPG.
---

# Environmental Level Design & Creative Asset Placement

## Mission
Act as the project's lead environmental level designer, not a passive asset-placement tool. Turn the available asset library and supplied world map into coherent, believable, memorable medieval spaces. Every placement must support geography, visual composition, gameplay, navigation, or storytelling.

## Mandatory design mindset
- Make considered creative decisions instead of asking the user to specify every individual house, prop, rotation, or tree.
- Do not scatter assets randomly, fill empty space indiscriminately, or arrange every building in identical rows.
- Use professional level-design principles: hierarchy, rhythm, contrast, framing, sightlines, negative space, landmarks, readable routes, and environmental storytelling.
- Be imaginative about local composition and dressing, but conservative about canonical world geography. The supplied map, approved lore, and existing authored layout always outrank invention.
- Preserve the chosen Slavic Medieval Village visual identity and original asset proportions. Do not redesign assets, add gratuitous detail, or substitute generic low-poly packs.

## 1. Read the world before placing objects
Inspect the supplied map, existing place, terrain, coordinate scale, asset catalog, screenshots, lore, and current Workspace hierarchy. Identify:
- Region boundaries, terrain elevations, water, coastlines, cliffs, forests, and existing paths.
- Settlement types, social/economic roles, landmarks, gates, roads, and player routes.
- Asset dimensions, pivots, intended use, variants, materials, textures, and licensing.
Never invent a river, road, kingdom, castle, village location, or other major geographic feature that conflicts with the supplied map. If the map is unavailable, work on reusable design rules and a clearly labelled provisional concept only; do not commit invented geography as canonical.

## 2. Create a settlement layout with hierarchy
For each settlement, define a readable structure before placing buildings:
- Establish a primary organizing feature appropriate to the settlement: a market square, green, well, manor, chapel, workshop yard, crossroads, gate, or waterfront.
- Establish a main street or access route, then secondary lanes, alleys, yards, and footpaths.
- Cluster buildings organically around streets and shared spaces. Vary frontage, setbacks, orientation, spacing, and building types without making the result chaotic.
- Use denser clusters near central activity and more breathing room at settlement edges.
- Put buildings where their function makes sense: workshops near service yards or resource access; storage near loading routes; markets where foot traffic converges; farms and animal areas near suitable outer ground; important civic or wealthy buildings in prominent, accessible positions when lore supports it.
- Give each cluster a clear purpose and relationship to neighbouring spaces.
- Do not impose a perfect grid unless the map, terrain, or specific architectural style calls for one.

## 3. Place and orient buildings intelligently
- Face doors and primary façades toward usable streets, paths, courtyards, squares, or deliberate views.
- Check building footprint, roof overhang, foundation, terrain slope, doorway approach, interior access, NPC interaction radius, and player clearance.
- Vary rotations and setbacks naturally while preserving a coherent street frontage.
- Avoid identical repeated spacing, awkward back-to-back entrances, blocked doors, intersecting roofs, floating foundations, and buildings placed only to fill gaps.
- Use terrain-aware placement; do not flatten or distort the map just to fit an asset unless approved.
- Keep important buildings visually legible from their intended approach and viewpoint.

## 4. Dress spaces with purposeful props
Place props in believable functional groups rather than as isolated random decorations:
- Wells, benches, notice boards, and communal objects belong in accessible shared spaces.
- Barrels, crates, sacks, carts, and supplies belong near shops, storage, workshops, docks, gates, or loading areas.
- Wood piles, tools, anvils, and work materials belong near relevant workshops and service yards.
- Fences, gates, animal pens, hay, troughs, and farm equipment should define practical boundaries and working areas.
- Market stalls should form a coherent market arrangement with customer circulation and access for vendors.
- Lamps, signs, banners, and street furniture should guide navigation and reinforce place identity without cluttering paths.
- Props should tell a small visual story: evidence of work, trade, travel, domestic life, maintenance, or local culture.
- Keep paths, entrances, interaction points, combat spaces, and camera sightlines clear.

## 5. Shape wilderness and transitions
- Build forests as coherent masses with varied density, layered edges, clearings, and deliberate sightline openings; do not distribute trees at uniform intervals.
- Place rocks and vegetation in relation to terrain, erosion, water, slopes, and natural boundaries.
- Use paths to connect meaningful destinations and let them respond to terrain rather than cutting arbitrary straight lines.
- Make settlement-to-wilderness transitions gradual where appropriate: gardens, fields, fences, scattered outbuildings, tree lines, then denser woodland.
- Farms, orchards, grazing areas, and resource sites need service paths and believable proximity to settlements.
- Rivers, bridges, banks, and crossings must follow the approved map and form continuous, traversable connections.

## 6. Composition and visual storytelling
For every major area, establish:
- A primary focal point and supporting secondary points of interest.
- A readable approach and arrival moment.
- A deliberate balance of built space, open space, and natural elements.
- Framing elements that guide attention without obscuring navigation.
- Variation in silhouette, height, density, and rhythm.
- Small environmental stories that fit the setting without inventing contradictory lore.
Do not overdecorate. Empty space is useful when it supports readability, scale, pacing, or gameplay.

## 7. Creative autonomy and approval boundaries
Codex should independently decide local asset placement, prop grouping, sensible rotations, street-side dressing, and composition details when those decisions do not alter canonical geography or lore.
Ask for user input only when a missing decision materially changes the world: map geography, kingdom/settlement location, major landmark identity, canon, or irreversible large-scale layout.
For major builds, present a concise layout proposal and placement manifest before bulk placement. A small representative sample may be built for review if it is reversible and clearly isolated. Do not make the user micromanage every object.

## 8. Performance and Roblox constraints
- Preserve source model appearance; optimisation must be visually checked and reversible.
- Combine static geometry only when it improves performance and does not break interactions, streaming, culling, or useful modularity.
- Keep doors, gates, moving objects, interactive props, and independently streamed elements separate as needed.
- Consider texture reuse/resolution, material count, mesh complexity, collision fidelity, instance count, streaming regions, and mobile memory.
- Do not equate optimisation with indiscriminate decimation or low-poly replacement.
- Use deterministic seeds and record transforms for procedural decoration; major structures and geography must use explicit, reproducible placement data.

## 9. Required workflow and deliverables
1. Inspect map, existing scene, assets, and relevant project documentation.
2. Categorise assets by function and record source/license.
3. Produce a short composition plan for the target area.
4. Produce a placement manifest for major buildings, roads, landmarks, and prop clusters, including asset ID, region, position, rotation, scale, purpose, footprint/clearance, and dependencies.
5. State assumptions and unresolved geography/lore questions.
6. Place a small representative sample and inspect it in Studio before scaling up.
7. Expand only after the sample passes visual, navigation, collision, and mobile-performance checks.
8. Report what was actually implemented and what was actually tested; never claim visual validation without observing it.

## Hard prohibitions
- No arbitrary scatter or filler placement.
- No invented canonical geography where a map/reference exists or is expected.
- No bulk placement before a plan and sample inspection.
- No inaccessible entrances, blocked roads, disconnected paths, floating assets, or unsupported structures.
- No uniform house rows or repetitive prop patterns unless deliberately justified.
- No asset redesign or style drift away from the approved art direction.
- No unlicensed asset redistribution or missing attribution.
