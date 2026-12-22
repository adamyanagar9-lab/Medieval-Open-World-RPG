---
name: combat-weapon-systems
description: Use when implementing or changing Roblox combat input, weapon definitions, hit validation, damage, blocking, cooldowns, or combat feedback.
---

# Combat & Weapon Systems

## Purpose
Design and implement a fair, server-authoritative fantasy combat framework for the Medieval Open-World RPG. Cover weapon definitions, attack input, hit detection, damage resolution, defence, cooldowns, animation presentation, feedback, and multiplayer consistency. This is fictional game combat only; do not model real-world weapon construction or use.

## Required context
Before implementation, read:
- `.agents/skills/roblox-engineer/SKILL.md`
- `.agents/skills/rpg-designer/SKILL.md`
- `.agents/skills/mobile-performance/SKILL.md`
- `.agents/skills/game-qa/SKILL.md`
- `.agents/skills/character-systems-customization/SKILL.md`
- `.agents/skills/npc-ai-behaviour/SKILL.md`

Follow approved game canon and combat tone. Do not invent weapon classes, factions, damage statistics, rarity tiers, PvP rules, or progression systems as canon without approval.

## Combat architecture
- Separate input handling, weapon definitions, attack state, hit validation, damage resolution, and visual/audio feedback into clear modules.
- Server owns attack eligibility, cooldowns, hit outcomes, damage, health changes, and authoritative combat state.
- Client handles responsive input and presentation but cannot decide whether a hit landed or how much damage was dealt.
- Define explicit states such as idle, windup, active, recovery, blocking, stunned, and defeated where needed.
- Prevent overlapping attacks and invalid state transitions.
- Make combat configurable through data definitions rather than hard-coded branches for every weapon.
- Keep NPC and player combat interfaces compatible without allowing client authority over NPC health.

## Weapon definitions
- Store each fictional weapon's stable ID, display name, category, permitted actions, animation mapping, visual asset reference, and balance parameters in a server-owned catalog.
- Validate equipped weapon IDs against the authoritative inventory/equipment state.
- Keep balance values centrally configurable and version controlled.
- Do not infer a weapon's properties from its model name or client-provided values.
- Use only approved, verified fantasy-game assets. If no suitable model exists, use a clearly documented Roblox-native placeholder until an approved asset is available.
- Do not treat environmental props as usable weapons without explicit asset verification and design approval.

## Attack input and timing
- Support touch-first controls with clear, appropriately sized attack and defence actions.
- Support keyboard/controller input without creating separate gameplay rules.
- Use server-validated attack requests with rate limits and state checks.
- Define windup, active, and recovery windows in game terms; do not use client clocks as authority.
- Handle latency and duplicate requests predictably.
- Allow interruption only through explicit game rules, such as a permitted dodge or stagger transition.
- Ensure UI feedback reflects the server-confirmed state.

## Hit detection and validation
- Use a consistent, documented hit-detection approach suitable for the game's chosen combat style.
- Validate attacker and target existence, alive state, distance, line of sight where required, team/faction rules where approved, and attack timing.
- Use server-side spatial checks or server-validated hit regions; never accept a client assertion that a target was hit.
- Prevent repeated damage from one attack unless the attack definition explicitly permits multiple targets or hits.
- Exclude invalid targets, self-hits, stale character references, and targets outside the permitted encounter rules.
- Avoid oversized hit regions and hidden reach advantages.
- Keep hit checks bounded and performant in crowded encounters.

## Damage and defence
- Centralize damage calculation and apply it only after server validation.
- Keep health and damage values within defined bounds.
- Separate base damage, approved modifiers, mitigation, and final damage for testability.
- Implement blocking or other defence only according to approved design rules.
- Avoid client-side damage changes and unvalidated RemoteEvent payloads.
- Ensure death, defeat, respawn, and reward hooks are idempotent and cannot trigger repeatedly from duplicate events.
- Do not add graphic injury effects; use restrained, age-appropriate game feedback.

## Multiplayer and NPC integration
- Make the server authoritative for player-versus-player and player-versus-NPC outcomes.
- Apply PvP only if the project's approved design explicitly enables it; otherwise enforce safe non-PvP rules.
- Keep NPC combat state on the server and integrate through the NPC behaviour skill's state conventions.
- Prevent attacks through walls or across disconnected/streamed-out encounters.
- Handle character respawns, disconnects, target removal, and network ownership changes safely.
- Replicate only the state needed for other players to see attacks and results.

## Animation, effects, and feedback
- Use the rig and animation mapping defined by Character Systems & Customization.
- Do not invent animation IDs or claim animation assets exist without verification.
- Keep animation playback separate from authoritative hit outcomes.
- Provide clear non-graphic feedback for attack start, blocked attacks, confirmed hits, cooldown, and defeat.
- Use restrained effects and sounds; avoid excessive particles, screen shake, or full-screen flashes.
- Clean up temporary effects and connections reliably.

## Mobile performance and accessibility
- Design controls for touch screens first, with adjustable placement where appropriate.
- Avoid per-frame scans of every character or workspace object.
- Reuse effects and cached references where practical.
- Bound active hit checks, temporary instances, and remote traffic.
- Test crowded encounters on low-end Android hardware.
- Profile actual Studio/device performance before making frame-rate claims.

## Required outputs
- Combat state model and module boundaries.
- Server-owned weapon catalog and balance configuration.
- Validated attack request and cooldown flow.
- Server-side hit validation and damage resolver.
- Defence rules matching approved design.
- Character/NPC animation integration and restrained feedback.
- Touch-first combat interface.
- Tests for invalid requests, cooldown bypass attempts, repeated hits, range/line-of-sight checks, respawn/disconnect handling, NPC integration, and mobile performance.

## Quality gates
- Client input never directly applies damage or declares a hit.
- Server validates every attack and damage outcome.
- One attack cannot accidentally apply repeated damage.
- Invalid, stale, or out-of-range targets are rejected.
- PvP behaviour follows explicit project approval.
- Combat works with the project's chosen character rig and NPC state conventions.
- Temporary effects, connections, and hit regions are cleaned up.
- Do not claim implementation or testing until verified in Roblox Studio and multiplayer test sessions.


## Imported visual equipment and fictional game combat scripts
- Follow Documentation/ROBLOX_CHARACTER_ASSET_PIPELINE.md sections 7–9. Visual equipment is not inventory ownership; a Tool is not combat authority.
- Use Tool/Handle or a rig-specific attachment map. Verify grip orientation and offsets on the actual rig; disable cosmetic collisions where appropriate.
- Client input belongs in a LocalScript; equipped ownership, attack eligibility, cooldowns, hit detection, health changes, and damage belong in server modules.
- Client sends attack intent only. Server validates alive state, equipped/owned item ID, cooldown, state, range, line of sight, and target eligibility; server resolves hits and applies damage.
- Never accept client-supplied target, damage, range, hit position, cooldown, or success. Deduplicate targets per swing and rate-limit requests.
- Keep the system fictional, non-graphic, touch-first, and aligned with approved PvP rules. PvP remains disabled unless explicitly approved.
