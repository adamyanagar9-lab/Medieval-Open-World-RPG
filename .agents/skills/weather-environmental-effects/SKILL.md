---
name: weather-environmental-effects
description: Build region-aware, configurable weather and atmospheric effects using Roblox-native systems with mobile performance controls.
---

# Weather & Environmental Effects

## Purpose
Create convincing rain, snowfall, fog, mist, wind, and storms that reinforce the world’s regions and seasons. Weather must be controllable, readable, and performant on low-end mobile devices.

## Required context
- Read root AGENTS.md and the art-direction, lighting, terrain, vegetation, water, and mobile-performance skills relevant to the task.
- Read ASSET_MANIFEST.md before implementation.
- Follow approved world geography and regional climate decisions. Do not spread snow, storms, or fog uniformly across the map.
- Weather changes must not alter canonical geography or block essential gameplay.

## Core implementation: Roblox-native systems
Use Roblox-native instances and properties rather than inventing or downloading weather models:
- `ParticleEmitter` parented to appropriately positioned `Attachment` instances for rain, snow, and localized mist.
- `Atmosphere` under `Lighting` for global atmospheric haze and distance visibility.
- `Clouds` under `Terrain` for cloud cover and cloud movement.
- `Sound` instances routed through `SoundService` or carefully positioned emitters for rain, wind, and distant thunder ambience.
- `Lighting` properties and restrained post-processing for time-of-day and storm mood.
- `Workspace.GlobalWind` and particle wind response for wind direction and drift.
- `Terrain` material painting or supported surface changes for regionally appropriate snow cover; do not fake a whole-map snow layer with a giant overlay.
- Small, controlled scripts for state transitions, emitter rates, sound fades, and brief lightning flashes.

## Rain
- Use downward-moving particle streaks from local emitter volumes around the player/camera area.
- Keep emitters above and around active play space; avoid a single enormous emitter spanning the whole world.
- Vary rate and particle appearance by rain intensity.
- Add rain ambience with smooth fades and optional localized roof/ground impact audio only where justified.
- Suggest wet conditions through restrained color/material adjustments and puddle placement only where supported; do not make every surface mirror-like.
- Keep indoor audio and visual intensity appropriately reduced where the building system supports it.

## Snowfall
- Use soft particle flakes with varied size, speed, and lateral drift.
- Use regional emitters and adjust density by altitude, biome, and weather state.
- Use Terrain snow materials or carefully authored local surface transitions only in approved cold regions.
- Do not accumulate snow dynamically across the whole world unless a tested, bounded system is explicitly required.
- Avoid oversized flakes, excessive screen coverage, or snow that obscures combat and navigation.

## Fog and mist
- Use `Atmosphere` for broad distance haze and visibility tuning.
- Use sparse, localized `ParticleEmitter` mist near marshes, rivers, forests, and low ground where appropriate.
- Avoid filling the entire world with overlapping transparent particle clouds.
- Keep critical landmarks, roads, enemies, and interaction targets visible at gameplay distances.

## Clouds, wind, and storms
- Use `Clouds` for broad cloud-cover changes.
- Drive wind direction and strength through a centralized weather state and `Workspace.GlobalWind`.
- Enable particle wind response where appropriate; use subtle scripted foliage motion only when it is efficient and tested.
- Use thunder audio sparingly and vary timing; do not make every storm event identical.
- Simulate lightning with brief, controlled lighting flashes and optional distant visual cues. Avoid rapid flashing or sustained full-screen brightness changes.
- Coordinate storm lighting with the day/night system instead of creating competing independent controllers.

## Weather architecture
- Implement a centralized weather controller with named states such as Clear, Overcast, LightRain, HeavyRain, Snow, Fog, and Storm.
- Keep tunable values in one configuration module: emitter rates, particle lifetimes, wind, cloud cover, atmosphere settings, sound volumes, transition durations, and mobile quality multipliers.
- Use smooth transitions and clean cancellation when weather changes mid-transition.
- Support regional weather volumes or region metadata so adjacent biomes can differ without abrupt visual seams.
- Avoid uncontrolled random weather changes; use documented weights, durations, and cooldowns.

## Mobile performance and accessibility
- Scale particle rates and effect distances by quality tier and device capability.
- Prefer a bounded active area around the player over world-wide particle simulation.
- Reuse emitters and sounds; do not spawn unlimited instances during transitions.
- Provide a reduced-effects mode and keep important gameplay visibility intact.
- Profile particle count, transparency overdraw, audio overlap, memory, and frame time on representative low-end Android hardware.
- Never claim a performance target is met without measurements.

## Workflow
1. Identify the approved region, season, time of day, and weather state.
2. Review the existing day/night and lighting controller before adding another controller.
3. Build a centralized weather configuration and state machine.
4. Add one effect at a time: rain, snow, fog/mist, then clouds/wind/storms.
5. Test transitions, region boundaries, interiors, visibility, and audio.
6. Add mobile quality scaling and reduced-effects behavior.
7. Profile representative scenes and record measured results.
8. Document exact Roblox instances, scripts, settings, and any remaining limitations.

## Validation checklist
- Weather matches the region and approved climate.
- No unsupported weather asset filenames or external models are introduced.
- Emitters are bounded and do not cover the entire world unnecessarily.
- Transitions are smooth and do not leave duplicate effects running.
- Fog preserves gameplay visibility.
- Snow cover is limited to appropriate terrain and regions.
- Lightning is brief and not rapidly flashing.
- Audio fades correctly and does not stack.
- Reduced-effects mode works.
- Low-end mobile performance is measured and reported.

## Required report
List weather states implemented, exact Roblox instance types and script/module paths, particle and atmosphere settings, region rules, audio behavior, mobile quality controls, Studio tests, performance measurements, and unverified items.
