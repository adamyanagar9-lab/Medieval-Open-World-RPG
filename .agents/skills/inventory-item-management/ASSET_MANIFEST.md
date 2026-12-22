# Inventory & Item Management — Asset Manifest

## Scope and evidence
This manifest records exact filenames found in the repository's supplied asset archive inventory. The listed models are **world props or visual context**, not verified inventory-ready item assets. Their pivots, scale, mesh structure, collision, textures, and suitability as pickup/equipment visuals have not been validated in Roblox Studio.

## Container and basket props
- `EA03_Prop_Container_Barrel_01d.glb`
- `EA03_Prop_Container_Basket_01a.glb`
- `EA03_Prop_Container_Basket_02.glb`
- `EA03_Prop_Container_Basket_03a.glb`
- `EA03_Prop_Container_Basket_04a.glb`
- `EA03_Prop_Container_Crate_01a.glb`
- `EA03_Prop_Container_Crate_02a.glb`
- `EA03_Prop_Container_Crate_03a.glb`
- `EA03_Prop_Vegetable_Basket_02.glb`
- `EA03_Prop_Tool_Basket_01.glb`

## Household item props
- `EA_Items_House_bowl_metal_01c.glb`
- `EA_Items_House_bowl_wod.glb`
- `EA_Items_House_bowl_wod_2.glb`
- `EA_Items_House_bowl_wod_powder_01a.glb`

## Other contextual props
- `EA03_Prop_Tool_Pick_01a.glb`
- `EA03_Prop_Tool_Stump_02a.glb`
- `EA03_Prop_Town_AnimalSkin_01b.glb`
- `EA03_Prop_Town_AnimalSkin_01c.glb`

## Asset limitations
- These filenames do not establish that the objects are collectible, stackable, equippable, or configured as Roblox Tools.
- No verified item icon set, inventory UI art, equipment-ready weapon/armour set, or item metadata catalogue is confirmed by this manifest.
- Do not turn every container prop into a loot container automatically; assign interaction behavior only where the approved game design calls for it.
- Do not treat contextual tools, animal skins, or bowls as player inventory items until their intended gameplay role and import suitability are confirmed.
- The FBX archive has not been established as a source of additional inventory-ready assets for this skill.

## Implementation fallback
Use Roblox-native UI and data structures for the inventory itself. World props may be imported selectively after inspection; use simple, consistent placeholder icons until verified item artwork is available. The inventory system must remain functional without any of the listed visual assets.
