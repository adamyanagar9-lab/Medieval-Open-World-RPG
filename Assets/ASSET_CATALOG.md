# Model and Source Archive Extraction

All model/source ZIP archives currently committed at the repository root are extracted by one command:

```bash
python Tools/extract_sandbox_assets.py
```

The script discovers every root-level `.zip` archive automatically and extracts every regular file (not just a hand-picked allowlist) into:

```
Assets/Imported/LocalOnly/AllArchives/<archive-name>/
```

It also writes `Assets/Imported/LocalOnly/AllArchives/EXTRACTION_REPORT.txt`.

## Archives included on main

- `glb.zip` — GLB model collection (previous inventory: 225 GLB files).
- `FBX.zip` — FBX model collection (previous inventory: 213 FBX files plus metadata).
- `Texture.zip` — texture images and related metadata.
- `LowPolyMedievalKingdomKit_FreeSampler_v1.0.1.zip` — Pocket Diorama character sampler.
- `LowPolyMedievalStarter_v1.0.0_Blender.zip` — KAMSTYX Blender source variant.
- `LowPolyMedievalStarter_v1.0.0_FBX.zip` — KAMSTYX FBX source variant.
- `LowPolyMedievalStarter_v1.0.0_FULL.zip` — KAMSTYX full source pack.

The script discovers archives rather than hard-coding this list, so future root-level ZIP model packs are included automatically.

## Important handling rules

- Extracted content is local-only and git-ignored by `.gitignore`; do not commit or redistribute extracted third-party asset files.
- Keep each archive's README, LICENSE, CREDITS, and attribution files alongside its extracted contents.
- Some packs contain duplicate FBX/GLB/Blender variants. Inventory first; do not import duplicate versions of the same model into the Roblox project.
- Codex should inspect file types and model previews, then choose Roblox-compatible assets; convert/import only what Roblox Studio supports and what the licence permits.
- Do not bulk-import every file blindly. Separate characters, NPCs, weapons, props, buildings, environment pieces, textures, and source/project files.
- The Pocket Diorama sampler includes three animated human FBX characters; its README states 1 unit = 1 metre and front faces -Y. Verify rig and animation compatibility in Studio.
- The KAMSTYX pack includes medieval weapon and shield models. Preserve its README, LICENSE, and CREDITS.
- Roblox Studio import, rig playback, attachments, collision, scale, materials, and mobile performance still require actual Studio testing. Extraction alone does not prove these work.

## Existing selected sandbox assets

The earlier selected-asset extractor output path `Assets/Imported/LocalOnly/Sandbox/` may remain from previous runs. The new all-archive output is separate at `Assets/Imported/LocalOnly/AllArchives/`.
