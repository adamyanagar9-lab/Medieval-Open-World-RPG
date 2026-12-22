---
name: inventory-item-management
description: Use when implementing or changing item definitions, player inventory, stacks, pickups, drops, storage, equipment transactions, or inventory persistence.
---

# Inventory & Item Management

## Purpose
Design and implement a reliable, server-authoritative inventory system for the medieval open-world RPG. Inventory behavior must integrate with character customization, equipment, combat, village economy, pickups, and persistence.

## Core architecture
- Keep item definitions separate from player-owned item instances.
- Give every item definition a stable `itemDefinitionId`; store display name, description, category, stack limit, weight (if used), icon reference, rarity (if used), and permitted actions in a central item registry. Use a separate unique `instanceId` only for owned items that need individual state or identity. Stackable quantities should normally store a definition ID plus count, not a unique ID per unit.
- Store player inventory as server-owned data. The client may request actions but must never decide ownership, quantity, price, equipment validity, or item effects.
- Separate inventory logic into small services/modules: ItemRegistry, InventoryService, EquipmentService, PickupService, StorageService, and persistence adapter.
- Use typed, validated request/response contracts through RemoteEvents/RemoteFunctions in ReplicatedStorage. Validate every request on the server and rate-limit repeated requests.
- Avoid duplicating item definitions across UI, world pickups, shops, crafting, and equipment.

## Inventory behavior
- Support stackable items and unique instances. Stack only when item ID and all stack-relevant metadata match.
- Define capacity deliberately: slot-based capacity first; add weight only if the game design requires it. Do not silently mix the two models.
- Support adding, removing, splitting, merging, sorting, and transferring items with atomic server-side operations.
- Handle full inventory, invalid item IDs, negative/zero quantities, overflow, duplicate requests, and interrupted transfers without item loss or duplication.
- Make pickup prompts readable on touch devices. The server rechecks distance, availability, capacity, and pickup state before granting an item.
- Dropping an item creates a server-owned world pickup with validated quantity and a controlled lifetime. Never trust client-supplied positions or item values.
- Storage containers use the same item model and validation rules as player inventory. Transfers should be atomic and protected against simultaneous access exploits.

## Equipment integration
- Define equipment slots centrally (for example: head, chest, legs, hands, accessory, and tool slots) according to the approved game design.
- Validate slot compatibility and item ownership on the server.
- Keep equipment state distinct from backpack contents; equipping and unequipping must be atomic.
- Notify character appearance and combat systems through clear interfaces. Do not let inventory UI directly alter HumanoidDescription, damage, or combat state.
- No wearable or combat-ready asset is assumed to exist unless verified in the asset manifest and imported/validated.

## User interface
- Build a polished, touch-first inventory panel with clear slot states, item counts, category filters, tooltips/details, and explicit equip/use/drop actions.
- Provide large touch targets, safe-area spacing, readable text, and predictable close/back behavior.
- Support desktop mouse/keyboard without making it the primary layout.
- Show pending/error states for server responses. Disable or debounce actions while a transaction is pending.
- Avoid excessive animations, expensive viewport previews, and per-frame UI work on low-end mobile devices.

## Persistence and data integrity
- Persist only canonical inventory and equipment data, not UI state or transient world objects.
- Validate and migrate saved data when schemas change. Apply sensible bounds to slot counts, quantities, metadata sizes, and item IDs.
- Use the project's existing profile/persistence layer if one is present; do not create a competing save system.
- Save through the established profile lifecycle and handle player departure, retries, and failed writes safely.
- Never overwrite valid saved data with an empty default after a load failure.
- Make grants, purchases, crafting outputs, and transfers idempotent where possible to prevent duplication on retries.

## Integration points
- Character systems: equipment slots and appearance updates.
- Combat systems: validated weapon/tool equipment and server-side combat checks.
- Village economy: shop transactions, currency deductions, stock, and item grants in one server-authoritative transaction.
- World systems: pickups, containers, loot, and persistence across streaming boundaries.
- Crafting (when implemented): consume ingredients and grant outputs atomically.

## Performance and security
- Keep item definitions static and shared; replicate only the data each client needs.
- Avoid sending the full item registry repeatedly.
- Do not create one RemoteEvent per item.
- Validate ownership, quantity, distance, cooldown, capacity, slot compatibility, and transaction state on the server.
- Treat client UI and all client arguments as untrusted.
- Test with multiple players, simultaneous container access, full inventories, disconnects during transactions, and low-end mobile devices.

## Definition of done
- All inventory mutations occur on the server and are validated.
- No duplication or loss occurs in tested add/remove/split/merge/equip/transfer flows.
- Save/load and schema migration preserve valid data.
- Equipment integrates through documented interfaces with character and combat systems.
- Touch UI is usable at phone resolution and remains responsive.
- Asset references are exact and clearly distinguish visual props from verified inventory-ready models.
- Studio import and runtime behavior are recorded as tested only after they have actually been tested.
