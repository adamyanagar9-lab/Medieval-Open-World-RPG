# UI Polish & Visual Feedback — Asset Manifest

This manifest records only confirmed archive references and distinguishes them from Roblox-native UI components that must be created in the project.

## Confirmed archive references

| Exact archive path | Confirmed format | Appropriate use | Limitation |
|---|---|---|---|
| `Texture/EA02_LPNP-Slavika_Colorsheet_v1.png` | PNG texture | Color and visual-palette reference for a cohesive medieval UI theme | Not a UI atlas, icon pack, font, panel, or ready-made interface |

## Dedicated UI assets not confirmed
- No dedicated UI icon pack, interface panels, buttons, inventory slot art, map markers, fonts, HUD elements, or menu backgrounds have been confirmed in the inspected archives.
- Do not invent asset filenames or claim the palette texture supplies finished UI components.
- If additional UI assets are found in the repository or Studio, inspect and record their exact paths and formats before referencing them.

## Roblox-native components to create/configure
- `ScreenGui` — screen-level interface containers.
- `Frame`, `ScrollingFrame` — panels and scrollable content.
- `TextLabel`, `TextButton`, `ImageLabel`, `ImageButton` — text, actions, and image-backed elements.
- `UIStroke`, `UICorner`, `UIGradient`, `UIPadding` — consistent panel and control styling.
- `UIListLayout`, `UIGridLayout`, `UIPageLayout` — responsive content organization.
- `UIScale`, `UISizeConstraint`, `UITextSizeConstraint`, `UIAspectRatioConstraint` — responsive sizing and text fit.
- `TweenService` — short, restrained transitions and feedback.
- `Activated` input handling — cross-device button interaction where supported.

These are Roblox engine instances/services, not files found in the uploaded archives. Codex must create and configure them in the project.

## Asset handling rules
1. Use the palette texture only as a visual reference unless its actual contents and intended use are inspected.
2. Prefer Roblox-native UI primitives and original project styling over unverified third-party UI packs.
3. Do not add placeholder image IDs, fonts, or icon paths and describe them as working assets.
4. Keep interface art consistent with the project's established medieval visual direction and mobile constraints.
