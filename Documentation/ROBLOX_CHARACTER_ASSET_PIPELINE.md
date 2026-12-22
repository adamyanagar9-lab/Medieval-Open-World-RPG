# Roblox Character, NPC, Equipment & Combat Asset Pipeline

This guide explains how to import downloaded medieval character/equipment packs into Roblox, make fully articulated animated NPCs, and connect visual equipment to fictional, server-authoritative gameplay. It does not prove that a specific pack is present, licensed, imported, rigged, or tested.

## 1. Required workflow and evidence

1. Read AGENTS.md, this guide, Assets/ASSET_CATALOG.md, and Assets/ASSET_MANIFEST.csv.
2. Inspect the actual ZIP contents. List exact filenames, formats, textures, materials, skeletons, animation clips, readme and licence files. Never invent filenames or assume a download completed.
3. Verify the licence permits intended use, conversion/modification, and any redistribution into the repository. Preserve notices and attribution. A free price is not a licence.
4. Stage untouched source archives separately from Roblox-ready exports.
5. Select one canonical format per model for the live place. Do not import duplicate FBX and GLB copies without a documented reason.
6. Import one representative character and one prop first. Validate before bulk import.
7. Verify rig, animation, collision, scale, pivot, attachments, NPC movement, and equipment flow.
8. Update the asset manifest with exact filenames and separate statuses: downloaded, inspected, licence verified, imported, rig verified, animation verified, Studio tested.
9. Run Studio tests when available. Otherwise mark Studio import/runtime checks NOT RUN.

## 2. Archive inspection and staging

- Extract archives into a temporary inspection directory; do not scatter loose files across the project.
- Preserve source files and notices, including FBX, GLB, glTF, OBJ, MTL, PNG, TGA, JPG, BLEND, animation, JSON, text, and licence/readme files when present.
- Inventory relative path, extension, size, and likely role. Match texture files to material references and verify UVs.
- Prefer FBX for skinned meshes and skeleton/animation interchange when provided. GLB/glTF may be suitable if the current Studio importer successfully preserves the needed mesh/skeleton data. OBJ is generally static geometry and is not a usable humanoid rig/animation source by itself.
- If a format is unsupported, convert a copy with Blender or another legitimate converter. Do not claim direct support without a successful import.
- Do not vendor source archives if the licence disallows redistribution or the archive is unnecessarily large. Keep source URL and provenance where redistribution is not allowed.
- Never strip licence files, attribution, creator metadata, or required notices.

## 3. Roblox Studio import checklist

1. Use Studio's current 3D Importer for the chosen FBX/GLB/OBJ file. Inspect the preview, scale, orientation, mesh count, textures, skeleton, clips, and warnings before confirming.
2. Compare against the EmaceArt Slavic village houses: proportions, silhouette, palette, texture density, roughness, and detail. Reject or adjust obvious style clashes.
3. Normalize scale, orientation, and pivot. Verify feet meet the ground and the forward axis is correct.
4. Separate visual meshes from simple gameplay collision. Use simple collision proxies for props; never use complex decorative geometry as a detailed hitbox.
5. Set CollisionFidelity, CanCollide, CanTouch, CanQuery, anchoring, mass, and collision groups intentionally.
6. Check texture resolution, material count, transparency, triangle count, and MeshPart count for low-end Android.
7. Test one sample in the sandbox under canonical lighting before bulk import.

| Format | Best use | Limitation |
|---|---|---|
| FBX | Skinned characters, skeletons, possible animation interchange | Verify imported joints and clip compatibility |
| GLB/glTF | Static meshes and supported skinned meshes | Verify exact importer support and skeleton preservation |
| OBJ | Static props | Not a substitute for a skinned character rig |
| PNG/JPG/TGA | Textures | Verify UVs, colour, transparency, and licence |
| BLEND | Source/conversion project | Must be exported to a supported interchange format |

## 4. Character rig standards: full 3D, not billboards

The game uses full 3D articulated Models. Never replace characters with BillboardGui, sprite sheets, flat planes, or two-sided wall images.

- Prefer R15-compatible rigs for player characters and NPC packs that map cleanly to R15.
- A custom humanoid skeleton may be retained for an NPC only when its imported hierarchy, joints, root, and animation clips are verified in Studio. Do not label a 25/26-bone skeleton R15 unless it actually meets the R15 rig contract.
- If a custom skeleton is incompatible, retarget/remap it in a permitted DCC workflow or rebuild the rig. Do not fake movement by rotating the entire mesh.
- Use Humanoid plus Animator for living player/NPC characters that need humanoid movement/health. Use AnimationController plus Animator for animated props/creatures that do not need a Humanoid.
- A working humanoid NPC needs a valid root part (normally HumanoidRootPart), a valid joint hierarchy (typically Motor6D joints), a Humanoid, and an Animator under the Humanoid.
- Imported character parts must not remain anchored. Anchor static scenery only. Set network ownership intentionally and keep authoritative NPC movement/health on the server.
- Avoid duplicate Animate scripts or multiple controllers competing for the same joints.

For every character record exact source filename, imported Model name, root/forward direction, rig type, joints, Humanoid/Animator, scale, pivot, ground alignment, collision, animation clip filenames, publish status, and any retarget/rebuild work. A static humanoid-shaped mesh is not an animated character until it has a working skeleton and joints.

## 5. Animation pipeline

Create shared animation sets per rig family:
- Locomotion: idle, walk, run, and jump/fall where needed.
- Social: talk, wave, point, greet, sit, stand.
- Work: hammering, carrying, sweeping, farming, cooking, or tending a stall only for roles that need them.
- Combat presentation: ready/guard, attack, block, hit reaction, dodge, defeat. Keep effects non-graphic.
- Special: mounted movement, emotes, scripted quest actions.

Roblox workflow:
1. Open the imported rig in Studio Animation Editor and confirm the correct joints appear.
2. Import supplied clips only against the exact compatible skeleton. If clips do not survive import, create/retarget them in Animation Editor or a legitimate DCC workflow.
3. Publish animations to the experience owner or owning group. Verify permissions.
4. Store published IDs in one config module. Use empty placeholders in templates; never invent numeric IDs.
5. Load tracks through Animator, cache/reuse them, and set priorities intentionally (Idle, Movement, Action).
6. Fade tracks on state changes; stop conflicts; handle failed loads with fallback.
7. Drive locomotion from actual Humanoid movement/state. A stationary NPC must not play a walk loop.
8. Test start/stop, turning, slopes, stairs, jump/fall, interruption, death, respawn, and replication to observers.

Example central configuration (IDs remain blank until published):
~~~lua
return {
    Villager = { Idle = "", Walk = "", Run = "", Talk = "", Work = "" },
    Guard = { Idle = "", Walk = "", Run = "", Ready = "", Attack = "", Block = "", Hit = "", Defeat = "" },
}
~~~

Example safe loader pattern:
~~~lua
local function loadTrack(animator, animationId, priority)
    if type(animationId) ~= "string" or animationId == "" then return nil end
    local animation = Instance.new("Animation")
    animation.AnimationId = animationId
    local ok, track = pcall(function()
        return animator:LoadAnimation(animation)
    end)
    animation:Destroy()
    if not ok then
        warn("Animation failed to load:", animationId, track)
        return nil
    end
    track.Priority = priority
    return track
end
~~~
Adapt to the actual controller/lifecycle, cache tracks, and do not load the same animation repeatedly.

## 6. NPC movement and behaviour

- Use PathfindingService:CreatePath() and ComputeAsync() to navigate around houses, walls, fences, trees, props, and terrain.
- Move humanoid NPCs through waypoint progression using Humanoid:MoveTo() and MoveToFinished; do not CFrame-teleport along routes.
- Handle Path.Blocked, Enum.PathStatus.NoPath, failed computations, jump waypoints, moving obstacles, timeouts, and failure to reach the final destination. Add bounded retries and fallback behaviour.
- Recompute only when destination changes materially or a path is blocked; use cooldowns and staggered updates.
- Use explicit role states such as Idle, Wander, TravelToWork, Working, Talk, ReturnHome, Patrol, Investigate, Recover. Enable only states appropriate to each role.
- Each NPC gets a stable ID and config: role, destinations, animation profile, speed, path costs, interaction range, and schedule.
- Nearby NPCs may run full movement/interaction logic. Distant NPCs use reduced simulation or schedule-only updates.
- Keep movement, health, and role state server-authoritative. Replicate only necessary state.
- Recover from stuck movement, falling, streaming, lost targets, and unreachable destinations.

## 7. Equipment models and attachment

Player equipment:
- Authoritative equipped item ID belongs to the inventory/equipment system. A Tool or visual model is presentation, not proof of ownership.
- For a held item, create a Roblox Tool with a correctly named Handle (or documented handleless design). Configure Grip/attachments only after checking imported pivot and orientation.
- Use few parts and simple collision. Disable unnecessary collision/touch/query on cosmetic pieces.
- Server validates ownership/equip eligibility before granting or equipping a Tool. Never let the client choose arbitrary asset IDs or create inventory entries.

NPC equipment:
- Attach approved visuals to the correct hand/attachment point. For R15 verify RightHand and the expected grip attachment; custom rigs may use different names.
- Use a verified Attachment/Motor6D/weld arrangement and reusable rig/item offset mapping.
- Make cosmetic props non-colliding and massless where appropriate.
- Remove/replace visuals on unequip, death, respawn, and model replacement.
- Never use a visual prop's Touched event as sole authority for damage.

## 8. Fictional equipment/combat script architecture

Adapt to existing project architecture; do not duplicate services:
~~~text
ReplicatedStorage/
  Remotes/RequestAttack          -- intent only; server validates
  Shared/AnimationConfig.lua
ServerScriptService/
  Combat/CombatService.server.lua -- cooldown, state, hit and damage authority
  Combat/WeaponDefinitions.lua   -- server-owned definitions
StarterPlayer/StarterPlayerScripts/
  CombatInput.client.lua         -- touch/keyboard input and presentation
StarterPack/TrainingWeapon/
  Tool and Handle
~~~

Server authority:
- Client sends attack intent only and, if needed, a stable item ID. Never accept client damage, target, hit position, range, cooldown, ownership, or attack success.
- Server verifies character, living Humanoid, currently equipped owned item, permitted state, cooldown, and target eligibility.
- Server performs bounded spatial hit checks using server-known transforms (server raycast/overlap query); validate range and line of sight.
- Deduplicate targets per swing. Apply damage only on server after validation.
- Use server-owned bounded balance values, per-player rate limits, and per-item cooldowns.
- Reject malformed, stale, oversized, or repeated requests.
- Keep PvP disabled unless approved game design explicitly enables it. Use restrained, non-graphic feedback.

Illustrative server request pattern (requires real inventory and combat modules; not a complete feature):
~~~lua
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local requestAttack = ReplicatedStorage.Remotes.RequestAttack
local lastAttackAt = {}

requestAttack.OnServerEvent:Connect(function(player, itemId)
    if type(itemId) ~= "string" or #itemId > 48 then return end
    local character = player.Character
    if not character then return end
    local humanoid = character:FindFirstChildOfClass("Humanoid")
    local root = character:FindFirstChild("HumanoidRootPart")
    if not humanoid or humanoid.Health <= 0 or not root then return end

    -- Resolve ownership/equipped state through the authoritative inventory service.
    local definition = ServerWeaponDefinitions[itemId]
    if not definition then return end
    local now = os.clock()
    local previous = lastAttackAt[player] or 0
    if now - previous < definition.Cooldown then return end

    -- CombatService resolves targets server-side; client never names a target.
    lastAttackAt[player] = now
    CombatService:ResolveServerAttack(player, character, root, definition)
end)

Players.PlayerRemoving:Connect(function(player)
    lastAttackAt[player] = nil
end)
~~~
Do not leave TODOs in a feature claimed complete. Implement schema validation, inventory ownership checks, server hit detection, per-swing deduplication, state transitions, and tests.

## 9. Sandbox acceptance tests

Characters:
- At least one civilian and one armoured character imported from verified source files.
- Full 3D articulated body; no billboard/sprite substitute.
- Root, joints, Humanoid/Animator, scale, pivot, textures, and collision verified.
- Idle, walk, run, turn, stop, interaction, and role animation work.
- No sliding/moonwalking, detached limbs, broken joints, floor sinking, or uncontrolled physics.

NPCs:
- Walk around a house and avoid walls/trees/fences; stop, turn, work, and resume.
- Blocked and NoPath cases recover without infinite retries.
- Streaming/removal/respawn cleans connections and references.
- A representative crowd does not cause excessive pathfinding or frame work.

Equipment/combat:
- Equipment attaches to correct hand and follows animations.
- Equip/unequip/respawn does not duplicate models or Tools.
- Invalid IDs, unowned equipment, dead characters, rapid/malformed requests are rejected.
- Server alone decides hit result/damage; one attack cannot repeatedly damage one target.
- No hits through walls or outside permitted range. PvP remains disabled unless approved.
- Touch controls work on a phone.

Performance/reporting:
- Check Android memory, mesh/texture counts, animation count, pathfinding load, and streaming.
- Test a representative crowd, not only one NPC.
- Record exact observed tests. Mark unavailable Studio/device tests NOT RUN.
- Do not call a pack ready until licence, import, rig, animation, and runtime statuses are separately recorded.

## 10. Definition of done

An asset is ready only when source/licence and exact filename are verified; Roblox import is confirmed; rig/joints and published animation IDs work; scale, pivot, materials, collision, and mobile cost are checked; NPC navigation or equipment attachment is tested; and the catalog/manifest is updated. Unverified steps must remain explicitly unverified.
