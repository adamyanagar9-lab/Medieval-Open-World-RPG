---
name: materials-textures-surface-quality
description: Create coherent, believable, optimized surface materials and texture workflows for the medieval open-world Roblox RPG.
---

# Materials, Textures & Surface Quality

## Purpose
Improve the perceived quality of terrain, roads, buildings, props, and foliage through coherent material selection, texture authoring, and correct surface configuration. Materials must support the established Slavic medieval art direction rather than make the world glossy, noisy, or stylistically inconsistent.

## Required context
- Read root `AGENTS.md`, `art-direction-visual-consistency/SKILL.md`, and relevant environment/asset skills.
- Read this skill's `ASSET_MANIFEST.md` before using source files.
- Preserve approved map geography and existing asset identity.
- Source archive presence does not prove a texture is imported or configured in Studio.

## Material language
Establish a controlled material library for:
- weathered timber and beams;
- pale, worn, and rough stone;
- cobblestone roads and masonry;
- packed earth, dirt, mud, and gravel;
- grass, moss, and vegetation ground cover;
- roof materials appropriate to verified architecture assets;
- metal and ceramic surfaces where source assets support them.

Use restrained variation in hue, value, roughness, and surface detail. Avoid plastic-looking wood, uniformly smooth stone, oversaturated grass, excessive metallic shine, and materials that look newer than the setting.

## Texture workflow
- Inspect source dimensions, format, color space, transparency, and intended use before import.
- Distinguish color/albedo maps from normal maps and other data maps.
- Configure normal maps as data, not as color textures.
- Check tiling scale against the physical dimensions of the surface.
- Avoid stretched texels, obvious repeated stamps, seams, and mismatched scale between adjacent assets.
- Use texture atlases or shared materials where appropriate to reduce material proliferation.
- Do not infer PBR channels that are not present in the source files.
- Preserve source files; do not overwrite originals when generating optimized derivatives.

## SurfaceAppearance and Roblox materials
- Use `SurfaceAppearance` only when the mesh and available maps support it.
- Verify UV layout and map compatibility before applying textures to a mesh.
- Use Roblox built-in materials when they provide a better performance/quality tradeoff.
- Do not assign a texture to unrelated meshes merely because it is available.
- Check material behavior under the project's actual lighting profiles.
- Keep material configuration centralized and documented where possible.

## Environment-specific standards
- Roads must remain visually legible against surrounding ground and vary naturally at edges.
- Timber buildings should have consistent wood scale and restrained weathering.
- Stone walls and foundations should read as masonry, not a flat grey color.
- Mud, wet ground, and marsh surfaces need controlled contrast; avoid excessive shine.
- Grass and foliage ground cover must blend with the terrain palette without becoming a noisy carpet.
- Material transitions should be deliberate and should not create hard accidental seams.

## Quality and performance
- Prefer a small, reusable material set over many near-duplicate materials.
- Avoid unnecessarily large textures, excessive unique SurfaceAppearance maps, and costly transparency.
- Consider texture memory and draw/render cost on low-end Android devices.
- Validate mip/texture appearance at normal gameplay distance.
- Do not claim mobile performance improvements without measurements.

## Coordination
Consult `art-direction-visual-consistency`, `medieval-art-and-assets`, `terrain-engineering`, `roads-infrastructure`, `medieval-architecture`, `vegetation-ecology`, `advanced-lighting-atmosphere`, `mobile-performance`, and `game-qa` as relevant.

## Validation checklist
1. Each texture is used for its intended surface and channel.
2. Texture scale matches the model and world scale.
3. UVs, seams, stretching, and repetition are checked in Studio.
4. Normal maps and color maps are configured correctly.
5. Surfaces remain coherent under day, dusk, and night lighting.
6. Material transitions are clean and readable.
7. Shared material reuse and texture memory are reviewed.
8. Low-end mobile appearance and performance are checked.
9. Any unverified import or runtime behavior is reported honestly.

## Required report
List exact source files used, materials and maps configured, target surfaces, Studio import/UV checks, lighting conditions reviewed, mobile measurements, skills consulted, and unverified items.
