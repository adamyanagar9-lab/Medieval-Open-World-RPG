# Codex Skill Routing â Medieval Open-World RPG

This document is the operational index for all skills in `.agents/skills/`. Root `AGENTS.md` is the project-wide authority. Each skill's `SKILL.md` is the domain procedure. Read the complete selected skill; do not rely on this index as a substitute.

## 1. How Codex must select and use skills

1. **Classify the request before editing.** Identify whether it is planning, asset discovery/import, world construction, gameplay implementation, UI, QA, performance, or Studio operation.
2. **Inspect first.** Read root `AGENTS.md`, inspect the actual repository files and relevant place hierarchy, and identify the current architecture. Do not assume an asset is imported or a feature exists because a document mentions it.
3. **Select the smallest complete skill set.** Load every skill that directly owns an affected system, plus required cross-cutting skills. Do not load all 29 skills for every task.
4. **Read exact skill files.** Open `.agents/skills/<skill-name>/SKILL.md`. Read that same folder's `ASSET_MANIFEST.md` only if it exists and the task uses assets. Also consult `Assets/ASSET_CATALOG.md` and `Assets/ASSET_MANIFEST.csv` for the shared catalog.
5. **State the selection in the plan.** List each selected skill and one short reason. If a skill is intentionally not used, explain only when its relevance could reasonably be expected.
6. **Resolve scope and ownership before coding.** One system owns each authoritative state. When skills overlap, follow the ownership rules in this document; do not implement duplicate controllers or services.
7. **Implement the requested scope only.** A skill is guidance, not permission to expand scope, invent canon, change approved geography, replace working architecture, or import unverified assets.
8. **Validate at the strongest available level.** Run static checks, tests, and Studio/device checks only when the required tools are actually available. Mark unavailable checks as NOT RUN, not passed.
9. **Update records.** Update relevant docs/catalogs/manifests when assets, interfaces, schemas, or architecture change. Do not create empty per-skill manifests merely to satisfy a reference.
10. **Report completion.** Name skills used, files changed, systems affected, tests actually run and their results, unverified areas, assumptions, and the next step.

## 2. Cross-cutting skills

| Skill | Load when | Do not load just because |
|---|---|---|
| `roblox-engineer` | Writing/refactoring Luau, services/modules, remotes, persistence, networking, debugging, or integrating systems | A purely visual/layout plan does not touch code |
| `game-qa` | Reproducing, testing, reviewing, or regression-checking a change; mandatory for gameplay/system changes | A plan-only discussion with no implementation or verification |
| `mobile-performance` | Measuring or optimizing rendering, memory, streaming, UI, input, effects, or device behavior; also load when a change has meaningful mobile risk | A small documentation-only change |
| `studio-mcp-workflow` | Any inspection or mutation through Roblox Studio MCP/Rustudio, or when Studio evidence is required | Editing repository files without Studio interaction |
| `rpg-designer` | Changing core loops, progression, quests, rewards, economy rules, player motivation, or feature balance | Purely technical refactor preserving game design |
| `art-direction-visual-consistency` | Establishing/reviewing palette, silhouette, composition, regional identity, or consistency across assets and scenes | Backend-only implementation with no player-facing visual change |
| `medieval-art-and-assets` | Finding, licensing, importing, cataloguing, optimizing, or replacing reusable external/repository assets | Placing already imported assets without changing their source/import state |

## 3. World, environment, and visual skills

| Skill | Load when | Scope / boundary |
|---|---|---|
| `world-builder` | Planning high-level region identity, exploration flow, landmarks, routes, and multi-discipline world composition | Coordinator/planning skill; it does not replace terrain, water, vegetation, or placement specialists |
| `world-generation` | Generating/revising approved macro geography: continent, coastlines, mountain systems, watersheds, broad biome regions | Owns macro landform generation; never commits new geography without the approved map/reference |
| `world-placement` | Creating spatial plans, placement manifests, transforms, or composing content within approved existing geography | Owns spatial placement records; not the detailed implementation owner for terrain, water, or vegetation |
| `world-environment-craft` | Applying shared natural-feature craft principles to an approved ridge, cliff, meadow, forest transition, wetland, or similar feature | General craft reference; use the specialist below for implementation details |
| `terrain-engineering` | Editing Roblox Terrain, landforms, voxel regions, terrain materials, or mesh/terrain transitions | Owns Terrain construction and voxel operations |
| `water-systems` | Building or revising approved rivers, lakes, marshes, shorelines, waterfalls, or water crossings | Owns water-body continuity, water geometry, and water-specific validation |
| `vegetation-ecology` | Planning/generating biome-specific trees, shrubs, grass, wetlands plants, forest edges, and density transitions | Owns ecological profiles and vegetation placement, not macro geography |
| `environmental-level-design` | Composing a major area, settlement layout, landmark hierarchy, sightlines, routes, and large-scale asset placement | Owns area composition and major placement, not fine building ornament |
| `environmental-detailing-set-dressing` | Dressing an already approved area with focused prop clusters and environmental storytelling | Owns local prop dressing, not settlement/region layout |
| `medieval-architecture` | Planning/assembling buildings, plots, interiors, building-scale circulation, and settlement architecture | Owns building/plot construction; connected road network belongs to roads-infrastructure |
| `architectural-visual-detailing` | Improving an existing building's silhouette, roof, openings, foundations, materials, and construction details | Building visual finish only; not settlement layout |
| `roads-infrastructure` | Building/revising connected roads, paths, bridges, crossings, gates, docks, piers, and route access | Owns route network and crossing construction; terrain owns surrounding landforms |
| `village-life-economy` | Planning settlement markets, homes, work areas, storage spaces, activity zones, and village-life staging | Primarily settlement composition/staging; actual currency, stock, purchases, and transactions require RPG + inventory + engineer skills |
| `materials-textures-surface-quality` | Selecting/configuring surface materials, texture maps, UV scale, SurfaceAppearance, and surface transitions | Owns surface quality; asset discovery/import remains with medieval-art-and-assets |
| `advanced-lighting-atmosphere` | Changing Lighting, ClockTime profiles, Sky, Atmosphere, Clouds, local lights, or post-processing | Owns lighting profiles and presentation; shared time/weather state must come from the environment controller |
| `weather-environmental-effects` | Adding/tuning rain, snow, fog, mist, storms, and regional weather transitions | Owns weather effects/state requests; does not create a second day/night or time authority |
| `animation-world-movement` | Adding character/NPC animation playback, foliage sway, wind response, water motion, fire, smoke, flags, or ambient movement | Owns motion/effect presentation; it does not make static meshes move automatically |
| `ui-polish-visual-feedback` | Designing/implementing/auditing HUD, menus, inventory presentation, dialogue, shops UI, settings UI, and responsive feedback | Owns presentation and UI interactions, not underlying inventory/economy/quest/combat rules |

## 4. Gameplay and player-system skills

| Skill | Load when | Scope / boundary |
|---|---|---|
| `character-systems-customization` | Player join/spawn/respawn, appearance, customization, rig conventions, character persistence, and equipment visuals | Owns character lifecycle and presentation; inventory owns equipment eligibility/state |
| `inventory-item-management` | Item definitions, owned inventory, stacks, pickups, drops, storage transfers, equipment transactions, and inventory persistence | Owns item and equipment data/state; UI only presents it |
| `combat-weapon-systems` | Attack input/timing, hit validation, damage, blocking, cooldowns, combat state, and combat feedback | Owns combat outcomes; inventory validates ownership/equipped eligibility, character skill handles rig/visual presentation |
| `npc-ai-behaviour` | NPC schedules, roles, navigation, state machines, dialogue interactions, merchants/guards/civilians | Owns NPC decision/state logic; shops/transactions require inventory/economy integration |

## 5. Common task bundles

- **New region / world-scale geography:** `world-generation` + `world-placement` + `world-builder`; add `terrain-engineering`, `water-systems`, `vegetation-ecology`, `roads-infrastructure`, or `environmental-level-design` only for systems actually changed. Add `art-direction-visual-consistency` for regional style review.
- **Terrain-only edit:** `terrain-engineering` + `world-placement`; add `world-generation` only if macro geography changes; add `game-qa` and `mobile-performance` for implementation/large edits.
- **River/lake/shoreline:** `water-systems` + `world-placement`; add `terrain-engineering` for banks/landforms and `roads-infrastructure` for crossings.
- **Forest/biome vegetation:** `vegetation-ecology` + `world-placement`; add `terrain-engineering` for landform changes and `mobile-performance` for bulk placement.
- **Town/village build:** `environmental-level-design` + `world-placement` + `medieval-architecture` + `roads-infrastructure`; add `village-life-economy`, `npc-ai-behaviour`, vegetation, or set dressing only when those areas are in scope.
- **Building detail pass:** `architectural-visual-detailing` + `medieval-architecture`; add `materials-textures-surface-quality` and art direction when surfaces/style change.
- **Focused prop dressing:** `environmental-detailing-set-dressing` + `world-placement`; add `medieval-art-and-assets` only if sourcing/importing assets.
- **Lighting/time/weather pass:** `advanced-lighting-atmosphere`; add `weather-environmental-effects` for weather, `animation-world-movement` for moving ambient effects, and `mobile-performance` when effects are numerous.
- **NPC feature:** `npc-ai-behaviour` + `roblox-engineer` + `game-qa`; add `mobile-performance`, `rpg-designer`, inventory/economy, or combat only when affected.
- **Inventory/loot/storage:** `inventory-item-management` + `roblox-engineer` + `game-qa`; add UI for presentation, economy for shop transactions, and character/combat for equipment integration.
- **Character/equipment:** `character-systems-customization` + `inventory-item-management`; add animation and combat when rig/playback or combat behavior changes.
- **Combat:** `combat-weapon-systems` + `roblox-engineer` + `game-qa`; add character animation and inventory when those interfaces are touched.
- **UI-only task:** `ui-polish-visual-feedback`; add the underlying system skill only if the task changes its data or rules.
- **Performance regression:** `mobile-performance` + `game-qa`; add the feature's owning specialist skill.
- **Studio MCP task:** `studio-mcp-workflow` + the domain skill for the change; do not treat MCP access as proof of runtime correctness without observing the test.

## 6. System ownership and conflict resolution

### World and spatial ownership
- Approved map and current approved world documentation own geography and canon. A skill cannot authorize new regions, roads, rivers, settlements, borders, or landmarks.
- `world-generation` owns macro landforms; `terrain-engineering` owns Roblox Terrain construction; `world-placement` owns spatial plans/transforms; `roads-infrastructure` owns route networks; `water-systems` owns water bodies; `vegetation-ecology` owns ecological placement.
- `environmental-level-design` owns area composition; `medieval-architecture` owns building/plot construction; `architectural-visual-detailing` owns building finish; `environmental-detailing-set-dressing` owns local prop clusters.

### Gameplay state ownership
- Inventory owns item definitions, player-owned item records, and equipment eligibility/equipped state.
- Character systems consume validated equipment state and apply character visuals; they do not create item ownership.
- Combat owns attack validation, damage, defence, cooldowns, and combat outcomes; it queries inventory/equipment state but does not mutate item ownership directly.
- NPC AI owns NPC state/schedules/navigation. Economy/shop transactions must be server-authoritative and coordinate inventory/currency mutations atomically.
- UI owns presentation and client interaction; it never becomes the authority for inventory, currency, rewards, combat, quests, or persistence.

### Environment/time ownership
- Use one shared environment-state/time authority for ClockTime, weather state, and GlobalWind. Do not create independent clocks or competing scripts that write the same global properties.
- Lighting owns lighting profiles and visual presentation, consuming shared environment state.
- Weather owns weather transitions/effects, publishing state to the shared authority rather than creating a second clock.
- Animation/effects consume wind/weather state. Setting `Workspace.GlobalWind` does not automatically animate arbitrary static MeshParts or models.

### Precedence
1. Root `AGENTS.md` and approved project documentation.
2. This routing/ownership document.
3. The selected specialist skill's implementation procedure.
4. Existing code architecture and verified asset capabilities.
5. New proposals, which remain non-canonical until approved when they affect geography, lore, architecture, or other user-approved design decisions.

If two skills disagree, do not silently blend incompatible instructions. State the conflict, follow the higher authority above, and choose the smallest safe change. Ask the user only when a decision would change approved canon or materially alter architecture.

## 7. Technical corrections and guardrails

These rules clarify older skill wording where it is ambiguous or technically inaccurate:

- **Terrain voxels:** Roblox Terrain `ReadVoxels`/`WriteVoxels` use 4-stud voxel resolution; regions must align to the voxel grid and array dimensions must match the region. Validate the API signature and target Studio version before writing.
- **Pathfinding:** Use Roblox path status values such as `Enum.PathStatus.Success` and `Enum.PathStatus.NoPath`; do not assume a `Partial` status enum exists. Independently verify that the final waypoint reaches the intended destination and provide bounded recovery when it does not.
- **GlobalWind:** `Workspace.GlobalWind` supplies environmental wind data/behavior to supported systems; it does not automatically sway arbitrary static models. Implement foliage motion explicitly with a suitable rig/bones or bounded pivot/tween approach after checking model structure.
- **Shaders:** Do not assume arbitrary custom shader code can be authored for ordinary Roblox MeshParts. Use supported Roblox materials, SurfaceAppearance maps, particles, bones/rigs, and native effects.
- **Streaming:** CollectionService tags classify/manage instances; tags alone do not configure streaming. Configure StreamingEnabled and region/model streaming behavior separately.
- **Inventory IDs:** Keep stable item-definition IDs separate from owned-instance IDs. Stackable quantities usually reference a definition ID plus count; use unique instance IDs only when individual instances need distinct state/identity.
- **Character spawn timing:** Inspect the current character-loading and profile lifecycle before changing spawn behavior. If spawn must wait for validated profile data, use the project's explicit character-loading gate and handle CharacterAdded/load failures and races; do not add a second competing spawn controller.
- **Asset evidence:** GLB/FBX archive presence does not prove Studio import, rigging, animation, collision, scale, licensing, or gameplay readiness. Verify each claim independently.
- **Test evidence:** Distinguish source inspection, static checks, unit/integration tests, Studio runtime tests, and physical-device tests. Mark unavailable checks as NOT RUN.

## 8. Asset and manifest lookup

- Shared catalog: `Assets/ASSET_CATALOG.md` and `Assets/ASSET_MANIFEST.csv`.
- Per-skill manifest: `.agents/skills/<skill-name>/ASSET_MANIFEST.md` only when that exact file exists.
- Do not assume every skill has a local manifest. Do not create placeholder manifests with guessed assets.
- For an asset task, record exact archive path/filename, source/provenance, format, intended use, limitations, and current import/Studio verification status.
- Do not import both GLB and FBX duplicates of the same model into the live place without a documented reason.

## 9. Completion report

Every implementation task must report:
- Skills loaded and why.
- Summary and exact files changed.
- Systems/interfaces affected and authoritative state owner.
- Exact assets used and their verification/import status, when applicable.
- Tests actually run, environment, and observed results.
- Checks not run or not possible, known risks, and unresolved assumptions.
- Whether the result is implemented, configured, proposed, or only documented.
- Next step.


## 10. Character, NPC, and equipment asset pipeline
For downloaded humanoid/NPC/equipment packs, Codex must read Documentation/ROBLOX_CHARACTER_ASSET_PIPELINE.md and select skills by task:

| Task | Required skills | Additional skills when relevant |
|---|---|---|
| Inspect/licence/import character or equipment pack | medieval-art-and-assets, character-systems-customization | animation-world-movement, art-direction-visual-consistency, mobile-performance |
| Rig or retarget a character | character-systems-customization, animation-world-movement, roblox-engineer | game-qa, mobile-performance |
| Create animated civilian/merchant/guard NPCs | npc-ai-behaviour, animation-world-movement, roblox-engineer | character-systems-customization, game-qa, mobile-performance, rpg-designer |
| Attach held equipment or implement fictional combat | combat-weapon-systems, character-systems-customization, inventory-item-management, roblox-engineer | animation-world-movement, npc-ai-behaviour, game-qa, mobile-performance |

Non-negotiable character acceptance: a humanoid character is a full 3D articulated rig, not a billboard/sprite/flat plane. Verify root, joints, Humanoid/Animator, scale, pivot, textures, and real animation playback. Test locomotion, turn/stop, interaction, and obstacle navigation in Studio.

Non-negotiable combat ownership: inventory owns item ownership/equip eligibility; character systems apply validated visuals; combat owns attack validation, cooldown, hit resolution, and damage; NPC AI owns NPC decisions/navigation. Clients request actions but never decide damage or hit targets. Keep PvP disabled unless approved. Follow the shared pipeline guide for import, animation, attachment, code layout, and sandbox checks.
