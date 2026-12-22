# World Blockout — Codex Task Plan

Status: ready for implementation planning; no terrain generated yet.

## Mandatory skill loading

For every environment/world task, read:
- `.agents/skills/world-placement/SKILL.md`
- `.agents/skills/environmental-level-design/SKILL.md`
- `.agents/skills/world-builder/SKILL.md`
- `.agents/skills/roblox-engineer/SKILL.md`
- `.agents/skills/mobile-performance/SKILL.md`

Also inspect `AGENTS.md`, `Documentation/World/WORLD_MAP_BLUEPRINT.md`, `Documentation/World/HYBRID_TERRAIN_IMPLEMENTATION.md`, the asset catalogue, existing place hierarchy and available Studio tools before implementation.

## Task 0 — Environment audit

- Identify the actual Roblox place/project format and available Studio/MCP connection.
- Inspect current Workspace hierarchy and existing scripts before edits.
- Inspect `Assets/ASSET_CATALOG.md` and the EmaceArt asset documentation.
- Confirm whether the GLB assets are physically imported into the place. Repository documentation alone is not proof of import.
- Report unavailable capabilities honestly; do not pretend Studio has run.

Acceptance: a concise audit listing current place state, available tools, existing systems, asset import status and blockers.

## Task 1 — Convert the concept into a measured map plan

- Use the expanded world map as the visual reference.
- Establish north = +Z and east = +X.
- Define normalized region polygons, coastline outline, major elevation bands and map boundaries.
- Place the one dominant Silvercrest Kingdom and provisional major cities.
- Propose major river source/outlet paths and road corridors.
- Label uncertain geography as a proposal.
- Do not invent unapproved regions or claim exact coordinates from the image.

Acceptance: machine-readable region/feature data plus a rendered or inspectable top-down planning view, with a list of unresolved decisions.

## Task 2 — Terrain generator design and small proof

- Implement a modular, data-driven Terrain generator compatible with the actual Roblox place.
- Add a small isolated test area or bounded proof-of-concept, not the entire world.
- Generate one terrain transition (for example, foothills into a valley) and one simple connected water route.
- Add selected custom mesh feature support with explicit asset references and collision settings.
- Include idempotent generation, deterministic seeds, bounds checks and cleanup limited to generator-owned instances.

Acceptance: proof-of-concept runs in Studio, can be rerun safely, and is inspected in the viewport. No claim of success without observed execution.

## Task 3 — Full geographical blockout

Only after Tasks 0–2 are approved:
- Generate the complete landmass and coast.
- Generate broad regional terrain and biome transitions.
- Add the major mountain systems, valleys, rivers, lakes and marsh basins.
- Keep cities, villages and detailed decoration out of this stage except for site markers.
- Save a checkpoint and provide aerial/ground inspection.

Acceptance: all approved regions are visually distinct and geographically connected; rivers, slopes, coast and traversal routes pass review.

## Task 4 — Roads and settlement sites

- Add road hierarchy and bridges after hydrology is stable.
- Add buildable settlement pads and site markers.
- Confirm terrain fit and route connectivity.
- Do not mass-place architecture until the blockout is approved.

Acceptance: routes connect intended sites and avoid unreasonable slopes or broken crossings.

## Task 5 — Mobile/performance validation

- Test with the intended streaming configuration.
- Inspect terrain, mesh, texture, collision, memory and rendering costs.
- Test on lower-end Android hardware when available.
- Record measured results and remaining risks.

Acceptance: measured Studio/device results are documented. Static code review is not a substitute for runtime testing.

## Codex execution rules

- Work in small, verifiable stages; do not attempt to generate the entire world in one pass.
- Use Composio for GitHub operations if the GitHub integration blocks or lacks permission.
- Do not modify the separate `Roblox-Game` repository; the RPG repository is `adamyanagar9-lab/Medieval-Open-World-RPG`.
- Preserve the approved Slavic medieval visual direction.
- Do not replace the EmaceArt style with generic low-poly assets.
- Do not reintroduce rejected KayKit assets.
- Do not overwrite existing game systems or delete project content without a scoped plan.
- Clearly distinguish planned, statically reviewed, Studio-executed and device-tested work.
- Stop at the current acceptance gate and report evidence before advancing.
