# Agent Instructions — Medieval Open-World RPG

## Mission
Build and maintain a polished, bright-medieval-fantasy Roblox open-world RPG. The world should feel cohesive, handcrafted, explorable, readable on mobile, and reliable in multiplayer. Use the established Slavic-inspired architecture and asset references where they fit the canonical visual direction in `Documentation/ART_DIRECTION.md`.

## Mandatory workflow
1. Inspect the repository, relevant files, current Roblox Studio hierarchy, and available MCP tools before editing.
2. Classify the task and select the smallest complete skill set using `.agents/skills/SKILL_ROUTING.md`.
3. Read the complete `SKILL.md` for every selected skill. Read its local `ASSET_MANIFEST.md` only if that exact file exists and the task touches assets. Also consult `Assets/ASSET_CATALOG.md` and `Assets/ASSET_MANIFEST.csv` for shared asset records.
4. For any world task, load only the world skills relevant to the actual scope; do not mechanically load every world skill. Preserve approved map geography and canon.
5. Write a short plan listing selected skills, files/systems affected, risks, and verification steps.
6. Make the smallest coherent change. Preserve working systems, existing data schemas, and approved geography.
7. Run static checks and actual Studio playtests when tools are available. Clearly distinguish source review, static checks, tests, Studio runtime verification, and physical-device testing.
8. Update relevant docs, asset records, and attribution when adding systems or third-party assets.
9. Report what was implemented, configured, proposed, and left unverified. Never claim a test, import, or Studio operation succeeded unless its result was observed.

## Roblox engineering rules
- Use Luau with `--!strict` where practical and meaningful types for public module interfaces.
- Keep authoritative gameplay state on the server: inventory, currency, rewards, combat outcomes, progression, quests, and persistence.
- Validate every client-to-server request. Apply rate limits, bounds checks, ownership checks, and distance checks where relevant.
- Never trust client-provided prices, damage, ownership, rewards, item counts, or progression.
- Use one clear owner for each piece of state; avoid duplicated sources of truth and competing controllers.
- Handle player leaving, respawning, reconnecting, retries, streaming, and shutdown paths.
- Prefer modular, testable services and explicit dependencies over giant scripts.
- Never invent Roblox APIs or MCP tool capabilities. Check current Creator documentation or inspect available tools when behavior is uncertain.

## World and asset rules
- Approved map and current approved world documentation are authoritative. Never invent or relocate regions, settlements, roads, rivers, coastlines, borders, or landmarks.
- The selected terrain architecture is hybrid: Roblox Terrain for broad landforms and water, with selective custom meshes for distinctive authored features. Follow `Documentation/World/HYBRID_TERRAIN_IMPLEMENTATION.md`.
- Prefer reusable modular kits and verified licensed catalog assets over unnecessary one-off scenery.
- Keep collision geometry simpler than visual geometry when appropriate.
- Use shared material/texture atlases where practical; avoid needless unique materials.
- Test imported mesh scale, pivots, collision, texture paths, and mobile rendering before treating an asset as ready.
- Record creator, source URL, license, pack/version, import date, and modifications in `Assets/ASSET_MANIFEST.csv`.
- Do not import duplicate GLB and FBX versions of the same asset into the live place without a documented reason.

## Visual quality gate
Before accepting a scene, check silhouette, scale, palette, lighting, composition, material consistency, clutter, navigation readability, and mobile legibility against `Documentation/ART_DIRECTION.md`.

## Safety and integrity
- Never commit API keys, tokens, cookies, private credentials, or personal data.
- Never claim a test passed unless it was run and its result observed.
- Do not delete or mass-rewrite project content without a scoped plan and approval.
- Respect upstream licenses; do not vendor or import assets when license/permission is unknown or incompatible.

## Skill system
The complete activation matrix, skill combinations, system ownership boundaries, technical corrections, and report format are maintained in `.agents/skills/SKILL_ROUTING.md`. That document is the required routing reference. It does not replace the selected specialist `SKILL.md` procedures.
