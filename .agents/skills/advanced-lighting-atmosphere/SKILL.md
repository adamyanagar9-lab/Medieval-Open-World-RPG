---
name: advanced-lighting-atmosphere
description: Build polished, readable, mobile-conscious lighting, sky, atmosphere, and time-of-day systems for the medieval open-world Roblox RPG.
---

# Advanced Lighting & Atmosphere

## Purpose
Create a convincing sense of time, weather, depth, and place through deliberate Roblox lighting. Lighting must strengthen the established Slavic medieval art direction while keeping terrain, paths, enemies, interactables, and navigation readable.

## Required context
- Read root `AGENTS.md`, `art-direction-visual-consistency/SKILL.md`, and relevant world/biome skills before implementation.
- Preserve approved geography, map layout, region boundaries, and settlement placement.
- Read adjacent `ASSET_MANIFEST.md`. It documents native Roblox systems, not imported lighting assets.
- Never claim Studio behavior or device performance was tested unless it actually was.

## Lighting architecture
- Centralize time-of-day and environment configuration. Avoid scattered, conflicting writes to Lighting properties.
- Separate global baseline settings from region-specific atmosphere and local light sources.
- Use a controlled day/night cycle with smooth transitions; avoid abrupt property jumps.
- Keep server-authoritative time/weather state where gameplay synchronization requires it, and replicate only the state clients need.
- Make transitions deterministic and resilient to player joining mid-cycle.
- Avoid running multiple competing day/night controllers.

## Time-of-day profiles
Design and review distinct profiles for:
- dawn: cool ambient fill with a restrained warm horizon;
- morning/day: clear natural visibility and readable colors;
- golden hour/sunset: warmer directional light and longer-feeling shadows without excessive orange grading;
- dusk: gradual shift toward cooler ambient light;
- night: dark enough to feel different, but navigable with readable paths and landmarks.

Treat numeric Lighting values as tuning parameters, not universal presets. Tune against actual in-game scenes and device output.

## Atmosphere and sky
- Use `Atmosphere` for controlled aerial perspective and distance depth.
- Use `Sky` for a coherent sky appearance and sun/moon presentation.
- Use `Clouds` only when their visual and performance cost is justified.
- Tune haze and density by biome without making forests, mountains, marshes, or towns unreadable.
- Avoid dense global fog that hides landmarks or creates artificial visibility walls.
- Keep distant terrain separation consistent with the world scale.

## Local illumination
- Use `PointLight`, `SpotLight`, and `SurfaceLight` selectively for torches, lanterns, windows, interiors, and landmarks.
- Place light sources where a plausible fixture exists; avoid floating or unexplained illumination.
- Use warm local light against cooler night ambience where appropriate.
- Prevent overlapping lights from washing out surfaces or causing excessive rendering cost.
- Prefer shared configurations and reuse over hundreds of unique light settings.

## Post-processing
- Apply `ColorCorrectionEffect`, `BloomEffect`, and `SunRaysEffect` conservatively and only when they improve the scene.
- Avoid heavy bloom, crushed shadows, extreme contrast, excessive saturation, and persistent glare.
- Ensure effects do not hide UI, obscure silhouettes, or reduce gameplay readability.
- Review the combined effect stack; do not add effects independently without checking the final image.

## Biome adaptation
- Forests: restrained canopy shade and local depth; preserve visibility on paths.
- Mountains: clear distance layering and readable rock/snow transitions.
- Wetlands: subtle haze and reflected light without opaque fog.
- Settlements: warm practical lights and clear street navigation.
- Open plains/coasts: preserve horizon and landmark visibility.
Biome profiles must remain compatible with the global art direction.

## Mobile performance and accessibility
- Profile on representative low-end Android hardware, not only Studio desktop preview.
- Limit active local lights, expensive shadows, particle/cloud effects, and post-processing.
- Provide a readable night experience and avoid relying on color alone to communicate hazards or interactables.
- Consider quality scaling for lower-end devices where supported.
- Do not promise a frame rate without measured tests.

## Implementation coordination
Consult `art-direction-visual-consistency`, `mobile-performance`, `environmental-level-design`, `world-environment-craft`, and `game-qa` as relevant.
Use Roblox-native services and effects; do not add external lighting assets unless inspected and recorded in the manifest.

## Validation checklist
1. Smooth transitions across the full cycle, including a player joining mid-cycle.
2. Day, dusk, and night are visually distinct but remain playable.
3. Paths, buildings, terrain edges, NPCs, and interactables remain readable.
4. No severe fog walls, color washout, overexposure, or distracting post-processing.
5. Local lights are placed plausibly and do not overwhelm one another.
6. Biome profiles reinforce, rather than contradict, art direction.
7. Low-end Android performance and visual quality are measured.
8. Unverified Studio/device behavior is clearly reported.

## Required report
List the Lighting architecture changed, profiles implemented, effects and local lights used, regions reviewed, skills consulted, screenshots/device tests completed, performance findings, and all unverified items.
