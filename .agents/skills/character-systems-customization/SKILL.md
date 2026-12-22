---
name: character-systems-customization
description: Use when changing player join, spawn, respawn, appearance customization, rig setup, character persistence, or equipment visuals.
---

# Character Systems & Customization

## Purpose
Build the player-character foundation for the Medieval Open-World RPG: character lifecycle, appearance customization, animation presentation, equipment visuals, saved character data, and reliable spawning/respawning. Keep the system modular so later progression, inventory, combat, and multiplayer features can integrate without rewriting the character core.

## Required context
Before implementation, read:
- `.agents/skills/roblox-engineer/SKILL.md`
- `.agents/skills/rpg-designer/SKILL.md`
- `.agents/skills/mobile-performance/SKILL.md`
- `.agents/skills/game-qa/SKILL.md`
- `.agents/skills/medieval-art-and-assets/SKILL.md`
- `.agents/skills/npc-ai-behaviour/SKILL.md` when sharing rig, animation, or character-data conventions.

Follow approved visual direction and game canon. Do not invent character classes, factions, body types, cultural identities, or progression rules that have not been approved.

## Character lifecycle
- Define a clear lifecycle: player joins, profile loads, character data validates, character spawns, character is controlled, character is removed, and player respawns or leaves.
- Keep the persistent character profile separate from the live Workspace character Model.
- Use stable identifiers for selected appearance options and equipped item definitions; do not persist arbitrary client-provided Instances.
- Handle profile-load failure, duplicate sessions, character death, reset requests, teleportation, and server shutdown without silently overwriting saved data.
- Make spawn points configurable and tied to approved world locations. Do not invent a starting town or spawn location.

## Appearance customization
- Store customization choices as validated, versioned data.
- Define allowed options through server-owned catalogs. Validate every requested option against the catalog before applying it.
- Keep appearance application deterministic and repeatable when a character respawns.
- Support a preview flow that does not save changes until the player confirms.
- Provide safe defaults when a saved option is missing, removed, or invalid.
- Keep the customization interface usable on touch screens and at narrow mobile resolutions.
- Do not create pay-to-win advantages or imply cosmetic choices change gameplay stats unless an approved game design explicitly defines that behaviour.

## Rig and animation foundation
- Choose and document the project's supported Roblox character rig standard before building animation content.
- Keep animation IDs and role mappings in one configuration source; do not scatter numeric IDs through scripts.
- Separate locomotion, idle, interaction, emote, and equipment presentation layers where practical.
- Avoid conflicting animation controllers or multiple scripts fighting over the same animation state.
- Handle missing, unavailable, or failed-to-load animations with a stable fallback.
- Verify that animations work with the chosen rig and do not assume an animation pack is compatible merely because it exists.
- Do not claim custom animation assets exist until their IDs, licences, and rig compatibility are verified.

## Equipment visuals
- Treat visual equipment as a presentation layer connected to authoritative inventory/equipment data.
- Attach approved accessories and models using documented attachment points and consistent naming.
- Validate item IDs and ownership/equip eligibility on the server before changing authoritative equipment state.
- Apply and remove visuals cleanly on spawn, respawn, equipment changes, and character replacement.
- Avoid duplicate accessories, orphaned Instances, excessive parts, and expensive per-frame attachment logic.
- Do not use environmental props as wearable equipment without a verified fit and approved design.

## Persistence and data integrity
- Use the project's selected profile/data persistence architecture; do not introduce a second competing profile system.
- Version the character schema and provide explicit migrations for schema changes.
- Validate types, ranges, string lengths, catalog membership, and collection sizes on the server.
- Use safe defaults and preserve unknown fields during migrations when appropriate.
- Do not save every frame or every cosmetic preview change.
- Never trust client-submitted profile tables, asset IDs, ownership claims, or spawn locations.
- Keep sensitive persistence operations server-side and handle throttling and transient failures.

## Multiplayer and replication
- Server owns saved data, spawn eligibility, equipment ownership, and authoritative character state.
- Clients may preview cosmetics and render local UI, but server validation is required before committing changes.
- Replicate only the state other players need to see.
- Handle character streaming and late observers without assuming every client has every character Model at all times.
- Avoid unnecessary RemoteEvent traffic and validate request frequency and payload size.
- Ensure one player's customization or respawn does not mutate another player's character.

## Mobile performance and usability
- Reuse approved assets and avoid excessive unique meshes, textures, accessories, and particle effects.
- Keep customization previews lightweight; clean up preview rigs when the screen closes.
- Avoid large per-frame UI or character scans.
- Test touch targets, scrolling, camera framing, and UI scaling on low-end Android devices.
- Profile actual device and Studio performance before making frame-rate claims.

## Required outputs
- Character lifecycle and spawn/respawn flow.
- Versioned character profile schema and migration rules.
- Server-owned customization catalog and validation.
- Documented rig standard, animation mapping, and fallback behaviour.
- Equipment visual attachment convention.
- Mobile-friendly customization and preview flow.
- Tests for profile failures, respawns, invalid customization requests, animation fallbacks, multiplayer replication, and mobile UI.

## Quality gates
- Live character Models are never treated as the persistent profile.
- All persistent choices are validated and versioned.
- Respawning reapplies valid saved appearance and equipment without duplication.
- Client previews cannot commit unvalidated data.
- Missing assets and animations fail safely.
- Character systems integrate with the existing persistence architecture.
- Spawn locations and character designs follow approved project canon.
- Do not claim a rig, animation, persistence flow, or customization UI is implemented or tested until verified in Roblox Studio.


## Imported rig and equipment integration
- Follow Documentation/ROBLOX_CHARACTER_ASSET_PIPELINE.md sections 2–5 and 7. Inspect actual skeletons; do not assume a pack's rig matches R15 because its listing says "rigged".
- Prefer R15-compatible player rigs. Custom NPC rigs require verified root/joints/Humanoid/Animator and compatible clips; otherwise retarget or rebuild.
- Keep animation ID maps central and role-based. Ensure idle/walk/run transitions follow actual movement, and action tracks fade/stop on interruption, death, respawn, and state change.
- Player equipment state belongs to inventory/equipment authority; this skill applies only the validated visual. Reapply once on spawn/respawn and remove old visuals to prevent duplicates.
- For NPC props, use a verified rig attachment map. R15 RightHand/grip attachment names must not be assumed on custom skeletons.
- Import is not completion: verify scale, pivot, foot alignment, textures, joints, animations, collision, and multiplayer visibility in Studio.
