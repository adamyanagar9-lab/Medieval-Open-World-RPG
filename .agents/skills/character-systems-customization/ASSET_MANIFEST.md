# Character Systems & Customization — Asset Manifest

## Inspection status
The currently inspected repository GLB inventory contains 225 models. The inventory did not confirm a dedicated player character rig, humanoid NPC rig, wearable equipment set, or character animation pack.

The repository also contains an FBX archive, but no character rig or animation asset is currently verified in this skill's asset list. Re-inspect the archive and any future uploads before adding exact character assets here.

## Verified imported character assets

| Asset type | Exact filename / ID | Status |
|---|---|---|
| Player humanoid rig | None confirmed | Use a Roblox-native character rig until a project-approved rig is verified |
| Custom body/face assets | None confirmed | Do not assume these are included |
| Wearable armour/clothing | None confirmed | Requires separately verified assets and approved designs |
| Weapons or tools intended as character attachments | None confirmed as wearable/attachment-ready | Existing world props are not automatically suitable for character use |
| Animation pack | None confirmed | Use only verified Roblox animation assets compatible with the chosen rig |
| Character audio/voice assets | None confirmed | Not part of the inspected model archive |

## Roblox-native implementation resources

These are engine services or character infrastructure, not imported model assets:
- Roblox player character and Humanoid infrastructure.
- HumanoidDescription for supported avatar appearance workflows, where compatible with the chosen experience design.
- Animator and Animation instances for animation playback.
- Players and character lifecycle events for join, spawn, death, and respawn handling.
- ServerScriptService for authoritative profile, customization validation, and spawn services.
- ReplicatedStorage for shared catalogs and remote interfaces; sensitive decisions remain server-validated.
- DataStoreService or the persistence/profile system already selected by the project.
- Attachment instances and approved accessory models for equipment presentation.

Confirm API behaviour against the Roblox engine version and the project's chosen avatar configuration.

## Existing contextual props — not character assets

The following files exist in the village/architecture asset manifests, but are environmental props and must not be treated as wearable items or character rigs:
- `EA03_Prop_Tool_Pick_01a.glb`
- `EA03_Prop_Tool_Basket_01.glb`
- `EA03_Prop_Town_Bench_01a.glb`
- `EA03_Prop_Town_Bench_01b.glb`

They may appear in scenes near characters. Their presence does not establish that an attachment-ready version exists.

## Asset intake requirements
Before adding a character, clothing, equipment, or animation asset:
1. Record its exact repository path or Roblox asset ID.
2. Verify licence, ownership, and permitted use.
3. Confirm rig type, skeleton/attachment structure, scale, and animation compatibility.
4. Check materials, texture memory, part count, and mobile rendering cost.
5. Test import and appearance in Roblox Studio.
6. Add the verified asset and its intended role to this manifest.

## Limitations
- This manifest does not include a working character creator, persistence implementation, rig, animation set, or equipment system.
- Roblox-native services listed above are implementation resources, not downloaded assets.
- No unverified character or animation asset may be assumed to exist in the repository.
