# Approved 3D Asset Packs

## EmaceArt — Slavic Medieval Village / Free Fantasy Medieval Houses and Props

- Source: https://emaceart.itch.io/free-fantasy-medieval-houses-and-props-pack
- Visual direction: use the creator's Slavic medieval village aesthetic as the project's approved architectural and prop reference.
- Permission: the project owner reports receiving direct permission from the creator to include the supplied GLB and texture files in this public repository.
- Supplied archives inspected: glb.zip contained 225 GLB models; Texture.zip contained 10 entries (texture images plus metadata).
- Import/QA status: repository source presence does not prove Roblox Studio import or runtime validation. Test representative models for scale, pivots, materials, collision, mesh complexity, and mobile rendering.

## Pocket Diorama — Low Poly Medieval Kingdom Kit Free Sampler

- Source: https://pocketdiorama.itch.io/low-poly-medieval-kingdom-kit-free-sampler
- Archive: LowPolyMedievalKingdomKit_FreeSampler_v1.0.1.zip.
- Exact humanoid source models: models/swordsman_2.fbx, models/archer_2.fbx, models/peasant_woman.fbx.
- Animation clips documented inside the FBX/GLB files: swordsman (Idle, Walk, Wave, Run, Sit, Talk, Attack, Block, Hit, Die, Cheer); archer (Idle, Walk, Wave, Run, Sit, Talk, Attack, Hit, Die, Cheer); peasant woman (Idle, Walk, Wave, Run, Sit, Talk, Hit, Die, Cheer, Work).
- Source README says 1 unit = 1 metre and character front faces -Y. Verify imported orientation and rig/animation compatibility in Studio.
- Licence: free for personal and commercial projects and modification; model files themselves may not be resold or redistributed. Keep extracted copies local and git-ignored. Preserve LICENSE.txt and README.txt.
- Status: archive is committed; the three exact FBX files are available through the local extraction script. Roblox Studio import, rig playback, and runtime QA are NOT RUN.

## KAMSTYX — Low Poly Medieval Starter Pack

- Source: https://kamstyx.itch.io/low-poly-medieval-starter-pack
- Archive: LowPolyMedievalStarter_v1.0.0_FULL.zip.
- Exact equipment source models:
  - FBX/Weapons/SM_LPMS_Sword.fbx
  - FBX/Weapons/SM_LPMS_Mace.fbx
  - FBX/Weapons/SM_LPMS_BattleAxe.fbx
  - FBX/Shields/SM_LPMS_RoundShield.fbx
  - FBX/Shields/SM_LPMS_KiteShield.fbx
- Palette: Textures/T_LPMS_Palette.png; previews are under Previews/.
- Source documentation gives approximate dimensions: sword 0.90 m, mace 0.70 m, battle axe 0.85 m, round shield 0.80 m diameter, kite shield 1.00 m tall. Weapon pivots are at the grip point; verify actual orientation in Studio.
- Licence: free for personal/commercial use and modification; do not resell or redistribute the assets as asset files/packs. Keep extracted copies local and git-ignored. Preserve LICENSE.txt, README.txt, and CREDITS.txt.
- Status: archive is committed; the five exact FBX files are available through the local extraction script. Roblox Studio import, Tool attachment, and runtime QA are NOT RUN.

## Local sandbox extraction

Run from repository root:

    python Tools/extract_sandbox_assets.py

The script extracts only the listed FBX models, matching previews/palette, and source notices into Assets/Imported/LocalOnly/Sandbox/. That path is git-ignored to respect the pack licences. The committed ZIP archives remain the source of truth. Codex must run the script before reporting that the extracted files are available in its workspace.

## Asset handling rules

- Do not reintroduce rejected KayKit Medieval Hexagon or other unapproved stylized packs.
- Do not import duplicate FBX and GLB copies of the same model unless a documented technical reason requires it.
- Preserve source archives and creator notices. Do not modify or redistribute assets beyond each creator's licence/permission.
- Do not place assets into the final world until the approved world map and placement plan are available.
- Optimize only through documented Roblox-compatible variants; preserve source originals.
