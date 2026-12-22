---
name: ui-polish-visual-feedback
description: Use when designing, implementing, or auditing Roblox HUDs, menus, inventory presentation, dialogue, shop interfaces, settings, and responsive UI feedback.
---

# UI Polish & Visual Feedback

## Purpose
Create a cohesive, readable, mobile-first interface for a serious medieval fantasy RPG. The UI should feel like part of the world while remaining fast, legible, and practical during exploration and combat.

## First actions
1. Read root `AGENTS.md`, approved design/world documentation, and the relevant RPG, combat, inventory, character, art-direction, and mobile-performance skills.
2. Inspect the existing UI hierarchy and current gameplay systems before replacing or duplicating screens.
3. Identify the actual data and actions behind every UI element. Never ship decorative buttons that do nothing or display invented player data.
4. Keep shared styling tokens and reusable components centralized.

## Visual direction
- Use the established Slavic-medieval art direction: restrained parchment, timber, iron, muted earth, and controlled accent colors.
- Treat the palette texture as a color reference, not as a ready-made UI atlas.
- Use consistent typography, spacing, borders, corner treatment, icon scale, and interaction states.
- Preserve strong contrast and legibility. Decorative medieval framing must not overwhelm information.
- Avoid generic neon sci-fi styling, excessive gradients, clutter, tiny labels, and default-looking unstyled Roblox controls.
- Use iconography consistently; do not mix unrelated visual styles.

## Interface architecture
- Build reusable components for panels, buttons, tabs, tooltips, item slots, progress bars, notifications, and modal dialogs.
- Centralize theme tokens: colors, typography scale, spacing, panel treatments, strokes, and motion timings.
- Keep UI state synchronized with authoritative game systems. Server-owned inventory, currency, quest, and combat data must not be fabricated or trusted from client-only values.
- Separate presentation from game logic. UI controllers should call clear interfaces rather than duplicate gameplay rules.
- Support loading, empty, unavailable, error, selected, disabled, hover, pressed, and focused states where relevant.
- Clean up event connections and temporary UI instances when screens close or are replaced.

## Core RPG screens
Implement only screens supported by existing or planned game systems:
- HUD: health, stamina, relevant status effects, and compact contextual prompts.
- Inventory/equipment: item identity, quantity, rarity only if the game defines it, equipment slots, comparison, and clear empty states.
- Quest journal: active objectives, progress, and completion state from real quest data.
- Map: player position and discovered locations only when supported by the world/map system; do not invent geography.
- Dialogue: readable speaker text and explicit response choices tied to NPC dialogue logic.
- Shops: real item listings, prices, affordability, and purchase confirmation from server-validated data.
- Settings: meaningful controls such as audio, graphics/effects quality, and input preferences only when implemented.
- Character screens: actual character stats and equipment, with clear distinction between base and modified values.

## Feedback and interaction
- Give immediate visual feedback for valid interactions: button press, selection, item pickup, quest update, purchase result, and contextual action availability.
- Use brief, restrained tweens for panel transitions, focus changes, and notifications. Respect reduced-motion preferences where feasible.
- Keep combat feedback quick and readable without covering the play area.
- Confirm consequential actions such as purchases or destructive item actions.
- Prevent double submission and repeated purchase requests while an action is pending.
- Provide clear error and retry states when a server request fails.
- Do not use color alone to communicate critical state; combine it with labels, icons, or shape.

## Mobile-first layout
- Design for touch targets and the actual supported screen aspect ratios, including narrow portrait devices.
- Keep essential HUD elements away from thumb zones only when practical and avoid blocking the center view.
- Scale and reposition layouts using constraints and responsive sizing rather than fixed desktop pixel assumptions.
- Check safe areas, text wrapping, scrolling, and keyboard visibility.
- Avoid dense multi-column layouts on small screens. Use tabs, pages, or progressive disclosure for secondary information.
- Ensure all core interactions work with touch; do not rely on hover-only affordances.

## Accessibility and performance
- Use readable text sizes, sufficient contrast, clear focus/selection states, and concise labels.
- Avoid excessive blur, transparency layers, gradients, and constantly animated UI.
- Pool or reuse transient notifications where practical.
- Avoid unnecessary per-frame UI updates; update from events and changed data.
- Test with long item names, large quantities, empty inventories, missing icons, localization expansion, and narrow screens.
- Keep UI responsive on low-end Android. Do not claim performance targets without device testing.

## Roblox implementation guidance
- Use Roblox-native UI instances such as `ScreenGui`, `Frame`, `TextLabel`, `TextButton`, `ImageLabel`, `UIStroke`, `UICorner`, `UIGradient`, `UIPadding`, `UIListLayout`, `UIGridLayout`, `UIScale`, and `TweenService` where appropriate.
- Prefer `UDim2` scale/offset combinations and constraints for responsive layouts.
- Use `AutomaticSize`, `TextWrapped`, and text constraints carefully to avoid clipping.
- Ensure buttons have appropriate `Activated` handling and work across mouse, touch, and gamepad where supported.
- Keep client UI scripts in the established project architecture and validate RemoteEvent/RemoteFunction boundaries.
- Never expose secrets or trust client-submitted prices, currency totals, inventory ownership, or quest completion.

## Validation checklist
- Verify every visible control has a real, tested action or is clearly non-interactive.
- Check UI at narrow portrait, landscape, and desktop sizes supported by the project.
- Test text clipping, scrolling, safe areas, focus navigation, and touch target usability.
- Test empty/loading/error/success states and server rejection paths.
- Confirm UI reflects server-authoritative state after respawn, reconnect, and updates.
- Profile UI-heavy screens on low-end Android.
- Report implemented screens, connected systems, placeholders, and anything not tested in Roblox Studio or on device.
