# Initial Build Plan — Medieval Open-World RPG

This document is the canonical first-development brief for the separate medieval fantasy open-world RPG.

## Project identity and isolation

- This repository is the dedicated project for the medieval fantasy open-world RPG.
- Treat this RPG as a completely separate experience; do not reuse an unrelated game's map, scripts, place configuration, or publishing workflow.
- Do not overwrite, delete, repurpose, or publish over any existing unrelated Roblox place or project.
- Create a distinct new Roblox place for this RPG. Keep its place/universe identifiers and publishing configuration separate.
- If the available Studio/MCP workflow cannot safely create a separate place, stop and report the exact blocker. Do not improvise by replacing an existing place.

## Phase 1 — Audit and clean project setup

1. Read `AGENTS.md` and the relevant skills under `.agents/skills/`. Follow them as mandatory project instructions.
2. Inspect this repository, available Roblox Studio/Rustudio MCP tools, and any connected place before making changes.
3. Confirm that the connected place is the dedicated RPG place before editing it.
4. Create a brand-new Roblox place for this RPG with a clean, simple baseplate.
5. Remove only default template clutter from the new place. Do not delete unrelated content.
6. Establish a maintainable Roblox/Luau project structure, using Rojo where appropriate and supported.
7. Organize project areas for world/terrain, buildings/structures, roads/bridges, vegetation, NPCs/enemies, player systems, inventory/equipment, quests/dialogue, combat, UI, and audio.
8. Establish a bright medieval-fantasy visual foundation consistent with `Documentation/ART_DIRECTION.md`.
9. Keep the initial place lightweight and suitable for mobile devices, including lower-end Android hardware.

## Phase 2 — Independent technical foundations

Build and test modular foundations that do not depend on final world geography:

- Player data and safe persistence boundaries
- Inventory and equipment architecture
- Player progression
- NPC interaction and dialogue framework
- Quest management
- Server-authoritative combat foundation
- Reusable interaction system
- Mobile-friendly input and controls

Implement functional foundations rather than decorative placeholders. Keep authoritative gameplay state on the server, validate client requests, and avoid unnecessary dependencies or paid services.

## Phase 3 — Asset preparation

- Inspect `Assets/ASSET_CATALOG.md` and the local asset library before creating or importing models.
- Prefer free assets with clearly compatible licenses.
- Verify the exact pack/tier license and attribution requirements before importing.
- Record creator, source URL, license, pack/version, import date, and modifications in `Assets/ASSET_MANIFEST.csv`.
- Inspect sample imports for scale, pivots, collision, texture paths, and mobile rendering before any batch import.
- Do not claim that catalogued assets have already been downloaded or imported unless that has actually happened.

## World-map gate — Follow approved geography

Use the approved world map and current world documentation as the authority for geography.

- Do not invent, relocate, or silently revise kingdoms, regions, settlements, roads, rivers, coastlines, borders, or landmarks.
- Do not generate or commit a large-scale landmass layout that conflicts with the approved map.
- Do not mass-place buildings, roads, bridges, rivers, forests, or landmarks without following the approved layout.
- Keep temporary test geometry clearly marked as disposable and separate from the intended world layout.

A clean baseplate, project organization, reusable systems, and other independent technical foundations may be completed while world-layout details are being implemented.

## Working and verification rules

- Work in small, coherent batches and make meaningful Git commits.
- Preserve existing work and inspect before editing.
- Use available MCP tools when they can safely perform the work; never invent tool capabilities.
- Never publish to an existing unrelated Roblox place.
- Never commit API keys, tokens, cookies, credentials, or private data.
- Run static checks and actual Studio playtests when available. Clearly distinguish tested, statically reviewed, and unverified work.
- Do not claim a place was created, opened, tested, or published unless the result was observed.
- No mandatory paid services.

## First execution task

Begin with an audit of this repository and the available Studio/Rustudio MCP connection. Then create the separate RPG place and clean baseplate, followed by independent technical foundations. Do not stop after writing a plan: implement what can be safely completed.

The completion report must state:

1. What was completed.
2. Which files and systems changed.
3. What checks and playtests were actually run and their results.
4. What remains.
5. Any blockers or unverified items.
6. Confirmation that the RPG place remains separate from existing unrelated experiences.
