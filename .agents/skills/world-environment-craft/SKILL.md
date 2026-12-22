---
name: world-environment-craft
description: Use when creating, sculpting, generating, refining, or placing natural world environments in the Roblox RPG, including mountains, ridges, waterfalls, rivers, cliffs, forests, trees, grasslands, coral reefs, wetlands, coastlines, deserts, snowfields, rocks, and biome transitions.
---

# World Environment Craft

## Mission

Build believable, visually rich, geographically coherent natural environments for the Medieval Open-World RPG. Work like a senior terrain artist, environment artist, and ecological level designer. Do not produce generic procedural noise, random prop scatter, smooth spherical hills, flat plates, or disconnected decorative features.

This skill teaches both **how to construct each feature** and **where and why it belongs**. Every feature must fit the terrain, climate, water flow, regional identity, player routes, sightlines, and the project's Slavic medieval visual direction.

## Required context and authority

Before working:
1. Read `AGENTS.md`.
2. For world/environment work, also load `.agents/skills/world-placement/SKILL.md` and `.agents/skills/environmental-level-design/SKILL.md`.
3. Read the approved world-map reference and current world layout documents. The approved map governs canonical geography; never substitute a random generated continent.
4. Inspect the existing Roblox place, terrain, asset catalog, imported meshes, materials, scripts, scale, and available Studio/MCP capabilities.
5. Determine the target region, intended player experience, approximate dimensions, elevation range, and mobile budget before building.

If the map or Studio scene is unavailable, state what cannot be verified. Work on reusable craft rules or an isolated proof of concept; do not invent canonical geography or claim visual inspection.

## Core terrain principles

### Build landforms from structure, not noise alone
- Establish macro landform masses first: mountain systems, uplands, valleys, plains, basins, shelves, and coastlines.
- Use layered methods: hand-authored guide curves or masks, ridge/valley networks, broad elevation fields, domain-warped multi-scale detail, slope shaping, and erosion-inspired drainage.
- Noise is a secondary source of irregularity. Never let one noise function define the entire landscape.
- Prefer asymmetric profiles, connected landforms, varied scale, and directional structure.
- Use Roblox Terrain for broad ground and water where suitable; reserve custom meshes for distinctive silhouettes, overhangs, waterfalls, reef formations, authored cliffs, and landmarks.
- Do not build broad landscapes from thousands of tiny Parts or piles of spheres.

### Reject the "big balls" failure
A hill or mountain is unacceptable if it resembles a sphere, dome, cone, evenly spaced bump, or inflated blob.
- Avoid radial falloff as the only shape function.
- Avoid isolated circular peaks with identical profiles.
- Use elongated ridges, linked peaks, uneven shoulders, saddles, spurs, gullies, and asymmetric slopes.
- Break silhouettes at multiple scales, but keep the underlying geology readable.
- Inspect the terrain from far away, at player height, and from oblique angles. A noisy surface is not automatically a believable landform.

### Scale and composition
- Work at a consistent stud scale. Record approximate heights, widths, slope ranges, water levels, and feature spacing.
- Establish a few dominant forms, supporting forms, and small details. Do not give every hill, tree, rock, or coral equal visual weight.
- Keep playable routes, entrances, combat spaces, landmarks, and long-distance sightlines clear.
- Leave purposeful negative space. Do not fill every gap with decoration.
- Blend transitions between materials and biomes with intermediate zones instead of hard arbitrary borders.

## Feature craft guides

## 1. Mountain ranges, peaks, ridges, and foothills

### Mountain-system layout
- Design a connected range with a clear geological direction, not a field of unrelated mountains.
- Use a primary spine or chain, secondary parallel ridges, branching spurs, saddles, passes, foothills, and drainage valleys.
- Vary peak spacing and height. Create a few dominant summits and many lower shoulders; avoid repeated equal-height peaks.
- Let the range respond to the world map, coast, regional boundaries, and river basins.
- Place passes where roads or traversal routes can plausibly cross. Do not make every slope traversable.

### Ridge construction
- Draw or define a ridge backbone as a curve or connected polyline.
- Build a narrow high crest with irregular shoulders and asymmetric falloff on each side.
- Branch secondary spurs from the backbone; taper them into foothills.
- Carve gullies between spurs and broader valleys between ridge groups.
- Vary crest sharpness: rounded old ridges, broken rocky crests, sharp alpine ridges, and exposed escarpments.
- Avoid parallel stripe repetition and perfect sawtooth patterns.

### Mountain profile and surface
- Combine broad massing with medium-scale rock structure and restrained fine detail.
- Use steep upper faces, broken ledges, talus fans, scree, exposed rock ribs, and gentler lower slopes.
- Add erosion channels that descend from high points and merge into streams.
- Snow belongs on cold/high aspects and should transition naturally into rock, alpine grass, or forest.
- Do not apply snow as a uniform cap independent of elevation, aspect, and climate.

### Foothills
- Reduce ridge height and sharpness gradually toward plains.
- Use rolling spurs, wooded slopes, open meadows, boulder fields, and stream-cut valleys.
- Foothills must connect the mountains to the surrounding region rather than end as a sudden wall.

## 2. Hills, plains, and grasslands

### Rolling hills
- Use broad, overlapping landforms with varied wavelength and height.
- Combine ridges, shallow basins, saddles, gentle slopes, and occasional steeper breaks.
- Keep hill groups directional where shaped by valleys, coastlines, or mountain spurs.
- Vary crest length and slope; avoid evenly spaced round mounds.

### Grassland composition
- Start with terrain that has broad undulations, drainage dips, and occasional rocky or wet patches.
- Build vegetation in layers: short ground cover, medium grasses, taller seed heads, sparse flowering accents, and occasional shrubs.
- Use patch masks and clustered distributions rather than a uniform carpet or a random scatter.
- Make density respond to moisture, slope, soil, grazing, paths, and proximity to water.
- Create visual rhythm with open grazing areas, denser meadow patches, shrub groups, and distant tree lines.
- Keep routes and combat sightlines readable. Reduce grass density along paths, around buildings, and in frequently traversed spaces.
- Use wind direction or a consistent orientation variation where the art style supports it; avoid identical upright blades.

### Meadow and field placement
- Meadows fit valley floors, foothill benches, forest clearings, and moist lowlands.
- Dry grassland belongs in drier uplands and rain-shadow areas.
- Farm fields should be near settlements and workable ground, with access paths and boundaries.
- Do not place lush grass on bare cliff faces, deep water, steep scree, or dry desert surfaces.

## 3. Forests and individual tree placement

### Forest structure
- Treat a forest as a shaped ecological region, not a uniform grid of trees.
- Define forest boundary, interior density, clearings, stream corridors, ridgelines, slopes, and transition edges before placing trees.
- Use clusters and groves with varied density. Mix dense interior patches with small gaps, glades, and navigable corridors.
- Create layered edges: isolated edge trees, shrubs, young growth, then denser canopy.
- Preserve paths, quest areas, combat spaces, building footprints, and landmark sightlines.
- Vary tree species, height, canopy width, trunk thickness, lean, and age within the approved asset style.
- Avoid identical spacing, identical rotations, repeated silhouettes, floating trunks, buried trunks, and tree canopies that form an unnatural flat ceiling.

### Where trees belong
- Use moisture-aware placement: denser growth near suitable streams and moist valleys, subject to flooding and species; sparser growth on exposed ridges and dry slopes.
- Place conifers in colder/highland regions where appropriate; deciduous and mixed woodland in temperate lowlands; scrub or sparse trees in dry zones.
- Use tree lines to frame roads, rivers, fields, clearings, and settlement edges without forming perfect walls.
- Keep large trees away from narrow roads, doors, bridges, spawn points, and required interaction zones.
- Use smaller trees and shrubs near transitions; reserve distinctive large trees for visual anchors.
- Do not put trees underwater, on bare rock faces, on unstable cliff edges, or inside building footprints.

### Placement method
1. Generate or author a forest-region mask.
2. Exclude paths, clearings, buildings, water, steep slopes, and critical sightlines.
3. Define species and size zones.
4. Place clustered groups with deterministic seeds and controlled variation.
5. Ground each trunk using terrain sampling or a verified placement method.
6. Inspect from player height and overhead.
7. Thin or relocate trees where navigation, composition, or performance suffers.

## 4. Rivers, streams, lakes, and waterfalls

### River networks
- Begin with watershed logic: high ground feeds tributaries; tributaries merge downstream; the main river reaches a lake, sea, or other valid outlet.
- Rivers must flow downhill overall. Avoid disconnected segments, uphill sections, abrupt ends, and arbitrary blue strips.
- Shape the channel into the land: narrow headwaters, steeper rocky streams, wider lower reaches, bends, floodplains, and deltas where appropriate.
- Vary width and depth with drainage area and terrain. Do not keep a river the same width from source to mouth.
- Use meanders on lower-gradient terrain; tighter channels and cascades in steep terrain.
- Keep banks continuous and blend water edges into terrain. Plan bridges only at actual route crossings.
- Place marshes and wetlands where low gradients, shallow water, and drainage conditions support them.

### Waterfall construction
A believable waterfall needs a complete landform and water path, not one floating transparent rectangle.
1. Choose a real elevation break: cliff lip, stepped rock shelf, hanging valley, or narrow gorge.
2. Make the upstream river approach the lip and visibly converge toward the drop.
3. Shape the fall with one or more water sheets or controlled mesh ribbons aligned to gravity and the rock face.
4. Add a plunge pool or downstream channel with believable depth and an exit route.
5. Use separate, restrained foam, spray, mist, and wet-rock accents near impact; do not cover the whole scene in white particles.
6. Add ledges, side channels, exposed rock, and irregular edges so the fall is not a perfect flat curtain.
7. Ensure the water visibly connects at the top and bottom. Check for gaps, clipping, floating water, and water flowing through solid rock.
8. Keep particles and transparent layers low-cost for mobile.

### Waterfall placement
- Use steep mountain streams, cliff edges, escarpments, and river steps.
- The upstream source and downstream outlet must both make geographic sense.
- Do not place a waterfall on a flat plain or where the map's river route does not support it.
- Waterfalls can serve as landmarks, but must not block required travel unless a route, bridge, or alternate path is planned.

### Lakes and banks
- Place lakes in basins or low areas with plausible inflow/outflow.
- Shape shorelines irregularly with coves, shallows, rocky edges, reeds, beaches, or marsh transitions according to region.
- Avoid perfect circles, flat water floating above terrain, and dry channels that do not connect.

## 5. Coral reefs and underwater environments

Coral reefs are ecological formations, not random colorful rocks. Use them only where the world setting supports a warm, shallow, sufficiently clear marine environment.

### Reef geography
- Place reef systems on shallow coastal shelves, around suitable islands, or along protected coastlines.
- Use fringing reefs close to shore, barrier reefs farther offshore with a lagoon, or patch reefs scattered across suitable shallow shelves.
- Respect depth transitions: reef crest, shallow reef flat, reef slope, sandy channels, seagrass areas, and deeper water.
- Avoid placing dense coral in deep ocean, cold water, muddy river mouths, freshwater, or heavily wave-exposed surf zones unless a specific stylized exception is intentional.

### Coral composition
- Build coral as varied colonies and clusters with different silhouettes: branching, plate-like, boulder, fan-like, and encrusting forms.
- Use restrained color families and regional palette coherence; do not make every colony neon or equally saturated.
- Vary colony scale, orientation, height, and spacing. Leave sand channels, rock gaps, and open patches.
- Place larger colonies in stable areas; use smaller fragments and low growth near exposed edges where appropriate.
- Add compatible underwater rocks, sand ripples, sparse seagrass, and carefully controlled fish/ambient life only if those systems exist.
- Avoid repetitive copies, floating coral, coral intersecting the water surface, and dense clutter that hides navigation.
- Use a small set of optimized reusable meshes or grouped assets rather than hundreds of complex unique models.

### Underwater readability
- Check color and silhouette at actual underwater camera distance and lighting.
- Preserve safe swimming routes, visibility, and mobile performance.
- Do not use excessive transparent layers, particles, or tiny decorative parts.

## 6. Cliffs, rock formations, caves, and boulder fields

- Cliffs should follow geological breaks: fault lines, river cuts, coastal erosion, mountain escarpments, or exposed strata.
- Use layered faces, ledges, fractures, talus, and slope transitions. Avoid a single vertical wall unless the location calls for it.
- Anchor boulders to slope and ground; vary scale and orientation, and group them in believable deposits.
- Place talus below steep rock faces and scree on steep exposed slopes.
- Caves need a readable entrance, plausible surrounding rock, and a safe approach. Do not fake a cave with a dark decal on a flat wall.
- Keep decorative rock collision simple and avoid blocking essential routes.

## 7. Wetlands, marshes, and mangrove-like zones

- Place wetlands in low-gradient basins, floodplains, lake margins, and slow-water outlets.
- Use shallow pools, channels, mud banks, reeds, sedges, sparse shrubs, fallen wood, and islands of firmer ground.
- Vary water coverage and vegetation density; avoid a uniform swamp texture.
- Provide navigable dry routes, stepping areas, boardwalks, or deliberate hazards as gameplay requires.
- Do not place dense reeds in deep water or dry uplands without a reason.

## 8. Coastlines, beaches, dunes, and underwater shelves

- Design coastlines from bays, headlands, coves, peninsulas, cliffs, beaches, tidal flats, and river mouths.
- Avoid smooth circular islands and identical repeated coves.
- Beaches need a gradual underwater shelf and a landward transition to dunes, grass, cliffs, or settlement frontage.
- Dunes should form wind-aligned ridges and hollows, with sparse adapted vegetation; do not make rows of identical sand mounds.
- Place rocky shores where exposed geology supports them and sandy beaches in suitable sheltered or depositional areas.
- Keep the underwater shelf connected to the shoreline and account for player swimming/boat routes.

## 9. Snow, alpine zones, and desert transitions

- Snow coverage should respond to elevation, climate, and aspect, with exposed rock, wind-scoured ridges, drifts, and melt zones.
- Alpine vegetation becomes shorter and sparser with elevation; use rock, scree, and snow above the tree line.
- Deserts need broad dune fields, rocky plateaus, dry washes, sparse scrub, and occasional oasis or water features only where geographically supported.
- Transition from forest to dryland through grassland, scrub, and exposed soil rather than a hard material boundary.
- Avoid placing lush vegetation uniformly across arid terrain or snow on every surface of a cold region.

## Placement logic and environmental relationships

Before placing any natural feature, answer:
- What larger landform or ecological system does it belong to?
- What controls its location: elevation, slope, aspect, water, climate, soil, wind, or shoreline?
- How does it connect to nearby terrain and other features?
- Does it support the map, player route, landmark composition, or regional identity?
- What must remain clear for navigation, gameplay, and sightlines?

Use deterministic, recorded placement data for repeatable procedural work. Randomness may vary local detail, never canonical geography.

## Common mistakes and rejection rules

Reject and fix:
- Spherical, bubble-like, evenly spaced, or identical mountains and hills.
- Flat terrain with random bumps pasted on top.
- Mountains with no foothills, valleys, passes, or drainage.
- Rivers that flow uphill, stop abruptly, or fail to reach an outlet.
- Waterfalls with no upstream channel, plunge pool, or downstream continuation.
- Water sheets that float, clip through rock, or look like a flat glass wall.
- Forests made from uniform rows or uniform random scatter.
- Trees floating, buried, intersecting buildings, blocking roads, or hiding landmarks.
- Grass covering every surface at the same density.
- Coral reefs placed in deep, cold, muddy, or freshwater locations without an authored reason.
- Coral colonies repeated like stamps or packed so tightly that no seabed remains visible.
- Perfectly circular lakes, islands, cliffs, or terrain blobs without a deliberate design reason.
- Hard biome borders, abrupt elevation changes, disconnected terrain chunks, and mismatched materials.
- Excessive small Parts, transparent layers, particles, unique materials, or expensive collision on decorative assets.

## Roblox implementation and performance

- Prefer Roblox Terrain for large continuous landforms, broad ground materials, and water when it gives the best result.
- Use custom meshes selectively for authored ridges/rock silhouettes, waterfalls, coral colonies, distinctive cliffs, and landmarks that Terrain cannot express cleanly.
- Use reusable asset variants, shared materials, and grouped static decoration. Keep interactive or independently streamed objects separate.
- Use simple collision for decorative geometry; preserve accurate collision only where gameplay requires it.
- Chunk large worlds with consistent edge sampling and shared border data. Neighboring chunks must use the same height, material, water, and biome rules at their shared boundary.
- Avoid one giant mesh or one giant script. Separate generation, data, placement, and validation.
- Use deterministic seeds and store important transforms. Never let regeneration move canonical rivers, roads, settlements, or landmarks unexpectedly.
- Budget vegetation, coral, particles, transparency, and mesh complexity for low-end Android. Use distance-based density/LOD where supported and test on target hardware.
- Do not claim mobile performance without an actual device or representative profiling.

## Required workflow for each environment task

1. **Inspect:** map, terrain, region, current scene, assets, materials, scale, and constraints.
2. **Analyze:** identify landform/ecological controls and gameplay purpose.
3. **Plan:** create a small annotated layout or placement manifest with feature locations, dimensions, elevations, dependencies, and exclusions.
4. **Build a representative sample:** include the feature and its transitions; do not bulk-generate the whole region first.
5. **Inspect visually:** overhead, oblique, and player-height views; check silhouette, grounding, flow, scale, composition, and navigation.
6. **Correct:** fix the root cause rather than adding more random detail.
7. **Validate:** test chunk seams, collision, water continuity, path access, sightlines, instance/material counts, streaming, and mobile performance.
8. **Scale up:** expand only after the sample passes. Record seed, parameters, transforms, and known limitations.

## Quality gate

A feature is accepted only when:
- Its silhouette and scale read clearly at intended viewing distances.
- Its shape is connected to believable geography and transitions.
- Materials and vegetation match its climate and terrain.
- It is grounded, non-floating, and free of unintended intersections.
- It does not block required traversal or obscure important landmarks.
- It is not repetitive, noisy, or overdecorated.
- It fits the approved Slavic medieval visual direction.
- Its performance cost is appropriate for the target device.
- The report distinguishes visually inspected results from unverified implementation.

## Required task report

Report:
- Region and feature built.
- Construction method and key parameters.
- Placement rationale and dependencies.
- Assets/materials reused or created.
- Files and systems changed.
- Visual and technical checks actually performed.
- Problems found and corrections made.
- Remaining unverified items and next step.
