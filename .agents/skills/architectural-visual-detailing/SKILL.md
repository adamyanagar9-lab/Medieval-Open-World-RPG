---
name: architectural-visual-detailing
description: Improve the visual construction quality and medieval character of buildings and architectural spaces in the Roblox RPG.
---

# Architectural Visual Detailing

## Purpose
Make architecture feel structurally believable, regionally coherent, and visually finished. Add depth and readable construction details without turning buildings into over-decorated asset piles or harming mobile performance.

## Required context
- Read root AGENTS.md and the art-direction, medieval-architecture, medieval-art-and-assets, materials, lighting, environmental-detailing, and mobile-performance skills relevant to the task.
- Read this skill's ASSET_MANIFEST.md before selecting source models.
- Follow approved world geography, settlement plans, architectural references, and established scale.
- Do not invent canonical building styles or asset availability.

## Architectural structure first
Before adding detail, ensure the building's primary form is sound:
- readable silhouette and roofline;
- believable foundations and ground contact;
- consistent wall thickness and openings;
- supported roof and upper-floor structure;
- clear entrances and functional circulation;
- coherent proportions relative to characters and nearby buildings.

Decorative trim must never disguise structural problems.

## Visual detailing principles
- Use timber framing, stone bases, lintels, sills, posts, braces, and beams where appropriate to the verified building type.
- Give doors and windows depth through recesses, frames, shutters, and appropriate trim.
- Use roof edges, ridges, eaves, and supports to make roof construction legible.
- Break up large blank surfaces with purposeful structural divisions, not arbitrary ornament.
- Use restrained variations in masonry, timber, plaster, and roof surfaces.
- Keep details aligned to the building's construction logic and established Slavic medieval art direction.
- Avoid modern-looking profiles, excessive ornament, random beams, floating trim, and repeated decorative patterns.

## Asset and geometry discipline
- Prefer verified project assets and exact filenames in the manifest.
- Inspect dimensions, pivots, orientation, mesh topology, UVs, and collision before reuse.
- Use Roblox-native Parts or MeshParts only when appropriate and document newly created geometry.
- Reuse modular details consistently; do not create many near-identical one-off pieces.
- Do not fabricate model filenames or claim that an uninspected model contains a particular detail.
- Avoid importing duplicate GLB and FBX versions of the same source model into the live place.

## Building variation
Create visual variety through controlled differences in:
- footprint and height;
- roof pitch and roof silhouette;
- timber/stone balance;
- opening placement;
- foundation treatment;
- porch, awning, and support arrangements;
- restrained regional material choices.

Variation must remain within documented architectural families. Do not make every building unique in a way that breaks settlement cohesion.

## Gameplay and performance
- Preserve doors, windows, entrances, stairs, and interaction zones.
- Keep trim and decorative pieces from creating snagging collision.
- Prefer simple collision and reusable modules.
- Avoid excessive tiny parts, transparency, and unique materials.
- Consider camera distance, streaming, and mobile draw/render cost.
- Validate representative buildings on low-end Android; do not claim performance targets without measurements.

## Workflow
1. Identify the building type and approved architectural family.
2. Review its silhouette, scale, structure, and gameplay access.
3. Inspect relevant source assets and their manifests.
4. Fix primary construction/readability issues before adding ornament.
5. Add a small, consistent set of structural and surface details.
6. Check alignment, support, intersections, grounding, and material response.
7. Review at player distance and from common approach angles.
8. Test collision, navigation, and mobile cost in Studio.
9. Record exact assets and all unverified assumptions.

## Validation checklist
- Building silhouette and proportions remain readable.
- Added details follow plausible construction logic.
- Roofs, frames, beams, and foundations align and appear supported.
- No floating, clipping, z-fighting, or accidental gaps.
- Doors, windows, and routes remain functional and clear.
- Materials match the project palette and lighting.
- Architectural variety remains coherent across the settlement.
- Mobile cost and collision are reviewed.

## Required report
Record building types updated, exact asset filenames and native geometry added, structural changes, material choices, gameplay access checks, Studio validation, mobile measurements, skills consulted, and unverified items.
