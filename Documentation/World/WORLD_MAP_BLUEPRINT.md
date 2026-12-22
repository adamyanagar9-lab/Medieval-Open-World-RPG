# World Map Blueprint

Status: planning baseline — not a final measured map.

## Purpose

Translate the approved expanded fantasy map concept into a coherent, explorable Roblox RPG world. The concept combines:
- Reference 5 for the overall exploration-first geography and large wilderness areas.
- Reference 4 for town, village, road, bridge, and settlement composition.
- Reference 3 for the scale and surrounding landscapes of major cities.
- Reference 2 for one dominant kingdom and its territory.
- Reference 1 for natural mountain valleys, river systems, and terrain transitions.

The generated map image is a visual guide, not a texture to place over the world. Reconstruct the geography in 3D.

## World design principles

1. One connected overworld, divided into regions for organisation and streaming.
2. One dominant kingdom, Silvercrest, with a capital and a territory containing smaller settlements and productive countryside.
3. Multiple major cities outside or beyond the kingdom's immediate territory. Their political status and names remain provisional.
4. Towns and villages should be distributed according to terrain, resources, routes, water access, and defensible positions—not evenly spaced.
5. Wilderness must occupy meaningful space between settlements. Do not fill every empty area with props or buildings.
6. Roads follow terrain and connect useful destinations. Rivers must have coherent source-to-outlet flow.
7. Preserve the serious Slavic medieval fantasy visual direction and the approved EmaceArt village aesthetic.
8. Keep the world suitable for mobile hardware. Visual quality must not depend on indiscriminate high-poly geometry.

## Provisional regional layout

Use the map's compass orientation. North is +Z; east is +X. Coordinates and boundaries are intentionally not fixed until a measured map layout and playable scale are approved.

| Region | Provisional map position | Identity and terrain |
|---|---|---|
| Frostpeak Mountains | Far north | High snowy mountain chain, glaciers, alpine valleys, narrow passes |
| Icewind Cliffs | Northwest/northern coast | Wind-exposed cliffs, cold coastline, steep headlands |
| Eldermist Forest | West | Dense temperate forest, clearings, streams, old ruins, woodland tracks |
| Silvercrest Kingdom | Central heartland | Dominant fortified kingdom, capital, farmland, villages, roads, rivers and defensive approaches |
| Stonehollow Highlands | East | Rocky uplands, ridges, ravines, quarries and isolated settlements |
| Stormpeak City | Eastern/northeastern urban region | Major city with a strong skyline and terrain-aware approaches; exact political status TBD |
| Moonshade Marshes | South/southeast lowlands | Wetlands, shallow channels, reed beds, raised paths and scattered settlements |
| Ravenbrook | Southwest/southern coast | Coastal port/trading town, harbour approaches and nearby countryside |
| Dawnridge | Southern interior | Transitional hills and agricultural/settlement zone; exact boundaries TBD |
| Sunspire Desert | Far southeast | Dry region with dunes/rocky desert, sparse water and oasis/route logic |

Names are working labels from the concept and can be revised. Do not invent additional kingdoms, cities, rivers, islands, or landmarks as established canon without recording them as proposals for approval.

## Settlement hierarchy

- **Great Kingdom:** Silvercrest Kingdom is the one dominant kingdom in the current concept. It contains the capital, defensive works, connected villages, farms, roads, and supporting economic sites.
- **Major cities:** Large urban centres with distinct functions and surrounding landscapes. Stormpeak City is a working label. Additional major cities require a map placement proposal before becoming canon.
- **Towns:** Regional trade, craft, river-crossing, mining, farming, or coastal hubs.
- **Villages/hamlets:** Small communities tied to nearby land, water, resources, or a route.
- **Remote sites:** Ruins, watchposts, mills, mines, shrines, bridges, caves and other points of interest.

## Geography rules

- Create a primary drainage logic for every major river: headwaters in high ground, connected tributaries where appropriate, coherent downstream flow, and an outlet into a sea, lake, or marsh basin.
- Rivers should shape settlement placement and crossings. Avoid arbitrary disconnected water segments.
- Mountain ranges need foothills and passable routes; do not make every ridge an impassable wall.
- Forest density should vary: dense cores, edges, clearings, undergrowth and sightline breaks.
- Marshes should be low and waterlogged; deserts should transition through dry scrub/rock rather than abruptly touching lush forest.
- Coastlines should include readable bays, headlands, beaches/cliffs and plausible harbour locations.
- Roads should form a hierarchy: kingdom/long-distance routes, regional roads, settlement streets, and footpaths.
- Bridges must align with actual river banks and road approaches.
- Preserve negative space and wilderness; do not turn the map into a continuous city.

## Coordinate and scale convention

- World north = +Z; east = +X; elevation = Y.
- Keep all map data in a single documented world coordinate frame.
- Use a normalized planning canvas first (0–1000 on each axis) for region placement. Convert to Roblox studs only after a playable world-size target is agreed and measured.
- Region polygons and route control points must be stored as data, not buried as unexplained constants in generator scripts.
- Every generated feature should have a stable ID, region ID, category, source/provenance, and deterministic seed where procedural variation is used.
- Do not infer exact stud dimensions from the illustrative image.

## Approval gates

1. Approve the top-down regional layout and coastline silhouette.
2. Approve the mountain, river, lake and marsh systems.
3. Approve major road corridors and settlement sites.
4. Approve the terrain blockout in Studio before detailed buildings and props.
5. Approve one representative settlement before populating the entire world.

## Out of scope until approved

Exact world dimensions, exact settlement coordinates, final political borders, complete river names/routes, additional kingdoms, island count, quest locations, and final travel times. Treat these as design proposals, not facts.
