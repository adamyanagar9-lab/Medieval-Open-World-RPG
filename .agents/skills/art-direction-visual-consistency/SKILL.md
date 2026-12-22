---
name: art-direction-visual-consistency
description: Establish and enforce a cohesive visual identity for the medieval open-world Roblox RPG across terrain, settlements, vegetation, props, materials, and distant composition.
---

# Art Direction & Visual Consistency

## Purpose
Make the entire game read as one intentional Slavic medieval fantasy world. Visual quality must come from coherent art direction, strong composition, and deliberate asset use—not random decoration, excessive detail, or indiscriminate asset scattering.

## Mandatory context
- Read the root `AGENTS.md` and relevant world/asset skills before changing the world.
- Preserve the approved world map, geography, region boundaries, settlement locations, and road/water layout. This skill does not authorize inventing or moving them.
- Read this skill's adjacent `ASSET_MANIFEST.md` before selecting any listed source asset.
- Treat archive presence and manifest entries as source evidence only. They do not prove an asset has been imported, configured, or tested in Roblox Studio.

## Visual identity
- Maintain a grounded Slavic medieval village and landscape identity.
- Prefer believable timber, pale or weathered stone, earth, thatch, and restrained roof colors where supported by the approved references and available assets.
- Use the verified Slavika color sheet as a palette reference, not as permission to recolor every asset indiscriminately.
- Keep material response, saturation, contrast, scale, and visual density consistent across neighboring areas.
- Give each biome and settlement a distinct but compatible identity. Regional variation must not break the overall world style.
- Avoid generic low-poly substitutions, mismatched asset packs, toy-like proportions, excessive saturation, and visual noise.

## Composition standards
- Compose scenes in foreground, middle-ground, and background layers.
- Preserve readable silhouettes for buildings, trees, ridgelines, and landmarks.
- Use controlled variation in height, spacing, orientation, and density; avoid obvious repetition and procedural uniformity.
- Keep important paths, entrances, landmarks, and gameplay spaces visually legible.
- Use negative space intentionally. Do not fill every empty patch with props.
- Judge scenes at close, normal gameplay, and distant camera ranges.

## Asset selection
- Prefer assets already in the repository when they fit the established style and purpose.
- Reuse a coherent asset family before introducing unrelated sources.
- Do not claim a contextual prop is a functional item, a tree model is a complete forest system, or a texture is correctly configured without implementation evidence.
- Do not invent filenames. Update the manifest only after inspecting the source archive or repository.
- When no suitable asset exists, state the gap and use a deliberate Roblox-native solution or request an appropriate source asset.

## Roblox implementation guidance
- Keep art direction separate from runtime placement logic.
- Coordinate with `medieval-art-and-assets`, `environmental-level-design`, `world-environment-craft`, `world-placement`, `world-generation`, `vegetation-ecology`, and `medieval-architecture` as relevant.
- Use shared material and palette conventions rather than one-off values scattered through scripts.
- Avoid unnecessary unique materials, excessive transparency, high-cost surface effects, and decorative geometry that adds little visual value.
- Preserve collision simplicity and mobile-friendly asset reuse.
- Do not merge unrelated systems or alter authoritative map data as a shortcut to visual polish.

## Review checklist
Before calling a scene visually complete, verify:
1. It belongs to the intended region and matches the approved geography.
2. Its palette, material language, scale, and silhouettes fit the game's identity.
3. Asset families look coherent together.
4. Composition has clear focal points and readable gameplay space.
5. Repetition, clutter, empty patches, and visual noise are controlled.
6. It remains readable from close, gameplay, and distant camera views.
7. Performance-sensitive choices are reviewed with `mobile-performance`.
8. Any Studio import, lighting, material, or runtime behavior not actually tested is explicitly marked unverified.

## Required task reporting
Report:
- visual areas and regions changed;
- assets used by exact filename;
- palette/material conventions applied;
- skills consulted;
- screenshots or camera ranges reviewed;
- performance checks completed;
- Studio/runtime items still unverified.
