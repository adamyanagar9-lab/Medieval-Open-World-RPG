---
name: npc-ai-behaviour
description: Use when implementing or changing NPC state machines, schedules, navigation, dialogue interactions, civilian, merchant, or guard behavior.
---

# NPC AI & Behaviour

## Purpose
Design and implement believable, performant, server-authoritative NPC behaviour for the Medieval Open-World RPG. Cover civilian routines, merchants, guards, service roles, dialogue interactions, schedules, navigation, and state transitions. NPCs must fit the approved settlement plans and established world lore.

## Required context
Before working on NPCs:
- Read `.agents/skills/rpg-designer/SKILL.md`, `.agents/skills/roblox-engineer/SKILL.md`, `.agents/skills/game-qa/SKILL.md`, and `.agents/skills/mobile-performance/SKILL.md`.
- For placement and settlement context, read `.agents/skills/medieval-architecture/SKILL.md`, `.agents/skills/village-life-economy/SKILL.md`, and `.agents/skills/world-placement/SKILL.md`.
- Follow approved map, settlement layouts, factions, character briefs, and quest canon. Do not invent named characters, political allegiances, settlement populations, or quest facts as established canon.
- Consult `ASSET_MANIFEST.md`. The inspected GLB pack did not confirm dedicated humanoid or animal character models.

## Behaviour architecture
- Use a finite-state machine or similarly explicit state model. Define states, valid transitions, entry/exit effects, timeouts, and recovery behaviour.
- Keep behaviour data separate from execution code: NPC role, schedule, home/work locations, dialogue IDs, interaction permissions, and tuning values should be configuration.
- Use role-specific behaviour profiles rather than one large script with scattered role checks.
- Separate presentation (animation, facial expression, sound) from authoritative gameplay state.
- Provide deterministic fallbacks when an NPC cannot reach a destination, loses its target, or encounters an unavailable service.
- NPCs should not become permanently stuck or repeatedly switch between competing goals.

## Role patterns
### Civilians
- Use schedule blocks such as home, work, errands, public gathering, and rest, only when these locations and roles are defined by the settlement plan.
- Give each routine a small set of meaningful destinations and bounded idle activities.
- Avoid simulating every villager at full detail when far from the player.

### Merchants and service NPCs
- Keep shop stock, prices, currency, ownership, and transaction validation in server-controlled systems.
- Separate shop availability from the NPC's visual presence or idle animation.
- Validate item IDs, quantities, prices, player distance, and transaction frequency on the server.
- Do not treat a prop arrangement as a functional shop until the trading system exists.

### Guards and other sentries
- Define patrol areas and allowed routes from approved level layouts.
- Use clear, bounded states such as stationed, patrolling, investigating a permitted event, and returning to post.
- Keep NPC navigation inside authored boundaries and avoid placing sentries where they obstruct public routes.
- Do not add aggressive combat behaviour, weapon tactics, or attack simulation as part of this skill. Combat behaviour belongs in a separately scoped and safety-reviewed combat system.

### Dialogue and interactions
- Store dialogue as data with stable IDs; keep presentation separate from branching logic.
- Validate interaction distance, NPC availability, quest prerequisites, and any requested state change on the server.
- Make repeated interaction safe and idempotent where possible.
- Provide accessible interaction prompts and clear cancellation/exit behaviour.

## Navigation and scheduling
- Use Roblox PathfindingService for navigation where appropriate; do not assume a path request always succeeds.
- Handle blocked paths, unsuccessful path results (including `Enum.PathStatus.NoPath`), moving obstacles, jump requirements, and waypoint progression that fails to reach the intended destination. Do not assume Roblox exposes a `Partial` path-status enum; verify the final waypoint against the intended destination and use bounded recovery.
- Recompute paths only when needed. Add cooldowns, retry limits, and fallback destinations to prevent pathfinding churn.
- Use path costs and tagged traversal areas to discourage routes through restricted, decorative, or unsafe spaces.
- Schedule decisions should be event-driven or ticked at a controlled cadence, not recalculated every frame.
- Use time-of-day and world-state services as shared inputs; do not create a separate clock per NPC.

## Performance and replication
- Use distance- or region-based simulation tiers: nearby NPCs receive full movement and interaction logic; distant NPCs use simplified schedule/state updates; inactive regions should not run expensive per-frame logic.
- Avoid one Heartbeat connection per NPC, unbounded loops, repeated path requests, and excessive remote events.
- Stagger expensive updates and use shared services for schedules, perception queries, and navigation requests.
- Keep authoritative decisions on the server. Clients may render cosmetic animation and UI but must not decide rewards, stock, quest completion, or NPC ownership.
- Respect StreamingEnabled and character replication. Reacquire streamed references safely and handle NPCs that are not currently present on a client.
- Profile on low-end Android devices; do not claim a target frame rate without an actual Studio/device test.

## Data and code structure
- Keep NPC definitions, schedules, dialogue, and role tuning in versioned data modules or clearly documented data assets.
- Give every NPC a stable ID independent of its display name or current Model instance.
- Use CollectionService tags or an equivalent registry to discover NPCs and assign role profiles.
- Centralize lifecycle management, scheduling, navigation requests, and interaction validation.
- Clean up connections, tasks, and references when NPCs despawn or their region unloads.
- Avoid trusting client-supplied NPC IDs or state; resolve and validate all requests server-side.

## Required outputs
- NPC role and stable-ID registry.
- State-machine diagrams or transition tables for each implemented role.
- Schedule and destination data tied to approved settlement layouts.
- Navigation configuration, fallback rules, and failure handling.
- Dialogue/interaction data with server validation rules.
- Simulation-tier and profiling plan for mobile and streaming.
- Studio test results for path failures, streaming, repeated interactions, and multiplayer consistency.

## Quality gates
- Every NPC has an approved role, location, and purpose.
- State transitions are explicit and recover from failures.
- Navigation does not routinely cross blocked or restricted spaces.
- Schedules use shared time/state services and bounded update rates.
- Rewards, stock, quests, and transactions are server-authoritative.
- Distant NPCs do not consume the same resources as nearby active NPCs.
- No character/animal asset is assumed to exist unless verified in the repository.
- Do not claim NPC behaviour, multiplayer correctness, or mobile performance is tested unless it was actually tested in Studio.


## Imported animated NPC characters
- Follow Documentation/ROBLOX_CHARACTER_ASSET_PIPELINE.md sections 2–6 before using downloaded packs.
- Confirm each NPC is a real articulated Model with valid root, joint hierarchy, Humanoid, and Animator. Do not use billboard/sprite characters.
- Prefer R15 compatibility. For custom skeletons verify actual joints and animation compatibility; retarget or rebuild instead of assuming.
- Map stable NPC ID to role, rig/animation profile, schedule, and destinations. Do not scatter animation IDs or attachment offsets.
- Use Humanoid:MoveTo() and waypoint progression, not CFrame teleporting. Handle Path.Blocked, NoPath, timeouts, jump waypoints, stuck recovery, and bounded retries.
- Connect movement state to idle/walk/run tracks. Work/interact clips play only in the matching state.
- Keep navigation, health, role state, and interactions server-authoritative. Use distance-based simulation tiers.
- Sandbox must prove an NPC can walk around a building, stop, turn, perform a role animation, recover from a blocked route, and replicate before roster acceptance.
