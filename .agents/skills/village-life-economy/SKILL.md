---
name: village-life-economy
description: Use when composing medieval village markets, homes, work areas, storage spaces, and settlement activity zones; use gameplay specialists for actual transactions.
---

# Village Life & Economy

## Purpose
Create believable everyday life and economic spaces in the medieval settlements using the verified prop library and Roblox-native gameplay systems. This skill covers visual storytelling, market and household layouts, craft/work areas, storage, and the foundations for future shops and village activity.

## Required context
For settlement-life work:
- Read `.agents/skills/medieval-architecture/SKILL.md` and its `ASSET_MANIFEST.md`.
- Read `.agents/skills/environmental-level-design/SKILL.md`, `.agents/skills/world-placement/SKILL.md`, and `.agents/skills/medieval-art-and-assets/SKILL.md`.
- Follow the approved world map, settlement plans, and existing canon. Do not invent settlement locations, economies, factions, or population claims.
- Consult this skill's `ASSET_MANIFEST.md` before selecting imported props.

## Core principles
- Make spaces communicate purpose at a glance: household, market, storage, food preparation, craft work, animal care, or public gathering.
- Compose small coherent prop groups rather than scattering isolated props or repeating identical clusters.
- Respect believable scale, access, work surfaces, storage capacity, and circulation.
- Keep paths, doorways, work areas, and player interaction zones clear.
- Use asset variety and rotation carefully; do not hide repetition with random clutter.
- Props are visual assets, not automatically functional gameplay objects. Do not claim a working shop, crafting station, animal, NPC, or economy exists until its system is implemented and tested.
- Preserve the Slavic medieval visual direction and avoid modern objects or anachronistic layouts.

## Settlement activity zones
### Markets and trade
- Define stalls and vendor footprints using the approved settlement layout; do not invent a new market district.
- Use baskets, crates, barrels, bowls, benches, and other verified props to communicate goods, storage, seating, and vendor activity.
- Leave readable customer circulation, vendor access, and clear approaches from adjoining streets.
- Vary stall inventories and prop arrangements by vendor role only when that role is established in project design.
- Treat prices, stock, currency, ownership, and transactions as gameplay data that must be implemented separately.

### Homes and daily life
- Use household furnishings and utensils to establish plausible living spaces.
- Group stove, seating, sleeping, bowls, and storage in ways that respect the building's actual interior dimensions and circulation.
- Avoid overfilling small interiors. Preserve access to doors, windows, stairs, and interaction points.
- Match household clutter to the documented inhabitants and building purpose; do not invent character backstories as canon.

### Craft and work areas
- Use the verified tool and work props to suggest practical activity areas.
- Provide clear working space around tools, benches, storage, and access routes.
- Do not label a prop arrangement as a functioning forge, workshop, or crafting station unless the relevant gameplay and interaction systems exist.
- For a new profession or production chain, document inputs, outputs, ownership, and gameplay loops separately before implementation.

### Animal care and outdoor plots
- Use the verified animal-breeding hovel and vegetable-patch fence only where the approved settlement plan supports them.
- The inspected asset set does not establish that animal models are available. Do not substitute static props or imply animals are present.
- Keep livestock and garden boundaries connected and purposeful; avoid blocking public routes or building entrances.

## Implementation workflow
1. Identify the approved settlement, building, and activity zone.
2. Read the architecture manifest and this skill's asset manifest; choose only assets that fit the zone.
3. Record a layout plan with prop groups, footprints, circulation, interaction clearances, and asset source filenames.
4. Place and orient props at correct scale. Inspect pivots, geometry, and texture appearance in Studio.
5. Use reusable, data-driven placement definitions for repeated market or household setups.
6. If adding interactions, keep authoritative economy and inventory state on the server; validate client requests and prevent duplicate or invalid transactions.
7. Add NPCs, animals, schedules, vendor stock, or production mechanics only through separately designed and tested systems.
8. Test the space at player scale, including mobile camera readability, pathing, collision, and streaming behavior.

## Roblox systems guidance
- Keep visual prop placement separate from economy, inventory, NPC, and interaction logic.
- Use server-authoritative stock, currency, ownership, and transaction validation for any future trading system.
- Do not trust client-submitted prices, quantities, balances, or item ownership.
- Make interactions idempotent and rate-limited where appropriate.
- Avoid one script per decorative prop, excessive physics, unnecessary touch events, and dense clutter.
- Static decorative props should use simple collision or no collision when appropriate and should not create needless physics simulation.

## Required outputs
- Activity-zone layout tied to an approved settlement/building reference.
- Exact source asset list using filenames from `ASSET_MANIFEST.md`.
- Prop-group placement plan with scale, orientation, and circulation notes.
- Separate specification for any proposed NPC, animal, shop, inventory, crafting, or economy feature.
- Studio validation notes for access, collision, visual readability, and mobile performance.

## Quality gates
- Every activity zone has an approved location and clear purpose.
- Every imported model is listed by exact source filename.
- Props fit their setting and do not obstruct navigation or interaction.
- Repeated layouts have controlled variation and do not look procedurally spammed.
- No visual prop is misrepresented as a working gameplay system.
- Economy and inventory state remain server-authoritative if implemented.
- No NPC or animal availability is assumed without verified assets or an implemented alternative.
- Do not claim Studio validation or mobile performance results without actually testing them.
