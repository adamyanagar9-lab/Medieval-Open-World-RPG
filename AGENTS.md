# Agent Instructions — Medieval World

## Massion
Build and maintain a polished, bright-medieval-fantasy Roblox open-world RPG. The game should feel cohesive, explorable, readable on mobile, and reliable in multiplayer.

## Mandatory workflow
1. Inspect the existing game repository, relevant files, current Studio hierarchy, and available MCP tools before editing.
2. Load only the skill(s) relevant to the task from `.agents/skills/`.
3. For any environment/world-building task, load ALL THREE:
   - `.agents/skills/world-placement/SKILL.md` for geography, placement planning, manifests, and validation.
   - `.agents/skills/environmental-level-design/SKILL.md` for creative composition, settlement layouts, building orientation, prop grouping, environmental storytelling, and local design autonomy.
   - `.agents/skills/world-environment-craft/SKILL.md` for the construction and ecological placement of terrain features, landforms, water, vegetation, reefs, and biome transitions.
4. Search `Assets/ASSET_CATALOG.md` and the local asset library before making a new mesh or requesting one.
5. Write a short plan with files/systems affected, risks, and verification steps.
6. Make the smallest coherent change. Preserve existing working systems and data schemas.
7. Run static checks and actual Studio playtests when the tools are available. Clearly distinguish tested, statically reviewed, and unverified work.
8. Update docs, asset manifests, and attribution when adding systems or third-party assets.

## Roblox engineering rules
- Use Luau with `--!strict` where practical and meaningful types for public module interfaces.
- Keep authoritative gameplay state on the server: inventory, currency, rewards, combat outcomes, progression, and persistence.
- Validate every client-to-server request. Apply rate limits and bounds checks to remotes.
- Never trust client-provided prices, damage, ownership, rewards, or progression.
- Use a single clear owner for each piece of state; avoid duplicated sources of truth.
- Handle player leaving, respawning, reconnecting, retries, and shutdown paths.
- Prefer modular, testable services and explicit dependencies over giant scripts.
- Never invent Roblox APIs or MCP tool capabilities. Check current API docs or inspect available tools.

## World and asset rules
- Prefer reusable modular kits over one-off scenery.
- Keep collision geometry simpler than visual geometry when appropriate.
- Use shared material/texture atlases where practical; avoid needless unique materials.
- Use terrain and water systems for broad natural features when they look better and perform better than thousands of tiny parts.
- Keep imported meshes within Roblox limits and test scale, pivots, collision, texture paths, and mobile rendering.
- Do not generate a new asset when a suitable licensed catalog asset already exists.
- Record creator, source URL, license, pack/version, import date, and any modifications in `Assets/ASSET_MANIFEST.csv`.

## Visual quality gate
Before accepting a scene, check silhouette, scale, palette, lighting, composition, material consistency, clutter, navigation readability, and mobile legibility against `Documentation/ART_DIRECTION.md`.

## Safety and integrity
- Never commit API keys, tokens, cookies, private credentials, or personal data.
- Never claim a test passed unless it was run and its result observed.
- Do not delete or mass-rewrite project content without a scoped plan and approval.
- Respect upstream licenses; do not copy skill text or assets from sources whose license is unknown or incompatible.

## Completion report
Every task report must include: summary, files changed, systems affected, tests actually run, test results, known limitations, and next step.

## Skill discovery and mandatory skill routing

Before starting a task, inspect the available skill directories under `.agents/skills/` and read the complete `SKILL.md` for every skill selected below. Also read its adjacent `ASSET_MANIFEST.md` whenever one exists and the task touches assets. Do not assume a skill's contents from its folder name. Skills are working instructions, not a substitute for inspecting the actual game code, assets, Studio hierarchy, or current design documents.

### Always-on selection rules
- Load `.agents/skills/roblox-engineer/SKILL.md` for implementation, architecture, Luau, networking, debugging, or integration work.
- Load `.agents/skills/mobile-performance/SKILL.md` whenever a change can affect rendering, memory, network traffic, UI, physics, streaming, or frame time. The target includes low-end Android phones; do not optimize by guesswork.
- Load `.agents/skills/game-qa/SKILL.md` when creating, changing, or validating gameplay systems, and define the actual tests before claiming completion.
- Load `.agents/skills/studio-mcp-workflow/SKILL.md` when interacting with Roblox Studio through MCP.
- Load `.agents/skills/rpg-designer/SKILL.md` when a task changes progression, player motivation, rewards, balance, game loops, or the relationship between RPG systems.
- Load `.agents/skills/medieval-art-and-assets/SKILL.md` whenever choosing, importing, modifying, or replacing visual assets.

### World, map, and environment
For every task that changes the world, map, terrain, settlement placement, or environmental composition, load all three original mandatory world skills listed in the Mandatory workflow section. Then add the relevant specialist skills:
- `.agents/skills/world-generation/SKILL.md` — world-scale generation, region structure, map authority, biome distribution, and large-scale geography.
- `.agents/skills/terrain-engineering/SKILL.md` — Roblox Terrain construction, landform shaping, terrain materials, and hybrid terrain/mesh boundaries.
- `.agents/skills/water-systems/SKILL.md` — rivers, lakes, marshes, waterfalls, shorelines, and waterfront systems.
- `.agents/skills/vegetation-ecology/SKILL.md` — vegetation selection, forest structure, density, ecological transitions, and ground cover.
- `.agents/skills/medieval-architecture/SKILL.md` — buildings, settlement structures, house modules, town structures, and architectural prop use.
- `.agents/skills/roads-infrastructure/SKILL.md` — roads, paths, fences, walls, gates, steps, piers, and connectivity.
- `.agents/skills/village-life-economy/SKILL.md` — village services, work areas, storage props, market context, and settlement activity. Load it for settlement/economy design, not for unrelated terrain work.
- `.agents/skills/world-builder/SKILL.md` — broad world-building coordination when the task spans multiple world disciplines.

### Gameplay and player systems
Load the specialist skill(s) matching the feature, plus the always-on implementation/QA skills above:
- `.agents/skills/npc-ai-behaviour/SKILL.md` — NPC state, navigation, schedules, interactions, dialogue, and civilian/merchant/guard behavior.
- `.agents/skills/character-systems-customization/SKILL.md` — player character lifecycle, appearance, customization, equipment visuals, and character persistence.
- `.agents/skills/combat-weapon-systems/SKILL.md` — combat architecture, weapon definitions, attack input, server validation, damage/defence, and combat feedback.
- `.agents/skills/inventory-item-management/SKILL.md` — item definitions, inventory data, stacks, pickups, drops, storage, equipment slots, inventory UI, and inventory persistence.
- `.agents/skills/village-life-economy/SKILL.md` — currency, shops, stock, purchases, selling, rewards, and village economic loops; combine with inventory skill when transactions grant or consume items.
- Combine character + inventory + combat skills when a feature crosses equipment ownership, appearance, and combat behavior. Preserve one authoritative owner for each state.

### Task-to-skill combinations
- New region or world map: world-generation + all three original world skills; add terrain, water, vegetation, architecture, and roads specialists according to the actual work.
- Terrain/river/forest work: all three original world skills + terrain-engineering; add water-systems and/or vegetation-ecology as applicable.
- Village/town/city build: all three original world skills + medieval-architecture + roads-infrastructure + vegetation-ecology; add village-life-economy and NPC behavior if services or activity are included.
- NPC feature: npc-ai-behaviour + roblox-engineer + game-qa + mobile-performance; add village-life-economy or combat only if those systems are affected.
- Inventory, loot, or storage feature: inventory-item-management + roblox-engineer + game-qa + mobile-performance; add village-life-economy for shop/economy transactions.
- Character/equipment feature: character-systems-customization + inventory-item-management; add combat-weapon-systems when combat equipment or combat state is affected.
- Combat feature: combat-weapon-systems + character-systems-customization when animations/rigs are involved; add inventory-item-management when owned/equipped items are involved.
- Cross-system feature: read every directly affected specialist skill. Do not omit a relevant skill just to minimize reading.

### Asset evidence and limitations
- Treat each `ASSET_MANIFEST.md` as an evidence list, not proof that a model is imported, correctly scaled, rigged, animated, textured, or ready for gameplay.
- Distinguish verified assets, contextual props, Roblox-native implementations, and missing assets. Never present a barrel, basket, bowl, or other prop as an inventory-ready item without validating its intended role and Studio import.
- Search the actual archives/catalog and record exact filenames. Never invent filenames or silently substitute a similar model.
- Do not import both GLB and FBX duplicates of the same model into the live place without a documented reason.
- The world map and approved geography documents are authoritative. Do not invent region boundaries, road routes, river courses, settlement locations, or landmarks. Treat provisional names/statuses as provisional unless confirmed by the approved map/docs.
- The chosen terrain architecture is hybrid: Roblox Terrain for broad natural landforms and water; custom meshes selectively for distinctive authored features and landmarks. Follow the terrain engineering skill and `Documentation/World/HYBRID_TERRAIN_IMPLEMENTATION.md`.

### Skill execution discipline
1. State which skills you loaded and why in the task plan. Keep the list concise but complete.
2. Follow their constraints together; if two skills appear to conflict, preserve project-level rules and existing architecture, explain the conflict, and choose the smallest safe integration.
3. Do not mechanically apply every skill to every task. Use the routing above and load additional skills when the task crosses boundaries.
4. Skills do not authorize broad redesigns, asset generation, destructive changes, or changes to approved geography. Follow the user's requested scope and existing approval gates.
5. When a task is complete, report which skills were used, files changed, systems affected, checks/tests actually run, unverified areas, and the next step.
