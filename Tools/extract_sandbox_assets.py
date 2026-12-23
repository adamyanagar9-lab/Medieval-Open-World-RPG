#!/usr/bin/env python3
"""Extract the approved sandbox character and equipment files from committed source ZIPs.

Extracted model files are local working copies and are intentionally git-ignored.
Run from the repository root: python Tools/extract_sandbox_assets.py
"""
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Assets" / "Imported" / "LocalOnly" / "Sandbox"
SOURCES = {
    "characters": {
        "archive": ROOT / "LowPolyMedievalKingdomKit_FreeSampler_v1.0.1.zip",
        "prefix": "LowPolyMedievalKingdomKit_FreeSampler_v1.0.1/",
        "files": [
            "models/swordsman_2.fbx", "models/archer_2.fbx", "models/peasant_woman.fbx",
            "preview/swordsman_2.png", "preview/archer_2.png", "preview/peasant_woman.png",
            "README.txt", "LICENSE.txt",
        ],
    },
    "equipment": {
        "archive": ROOT / "LowPolyMedievalStarter_v1.0.0_FULL.zip",
        "prefix": "LowPolyMedievalStarter/",
        "files": [
            "FBX/Weapons/SM_LPMS_Sword.fbx", "FBX/Weapons/SM_LPMS_Mace.fbx",
            "FBX/Weapons/SM_LPMS_BattleAxe.fbx", "FBX/Shields/SM_LPMS_RoundShield.fbx",
            "FBX/Shields/SM_LPMS_KiteShield.fbx", "Textures/T_LPMS_Palette.png",
            "Previews/Sword.png", "Previews/Mace.png", "Previews/BattleAxe.png",
            "Previews/RoundShield.png", "Previews/KiteShield.png",
            "README.txt", "LICENSE.txt", "CREDITS.txt",
        ],
    },
}

def safe_target(base: Path, relative: str) -> Path:
    rel = PurePosixPath(relative)
    if rel.is_absolute() or ".." in rel.parts:
        raise ValueError(f"Unsafe archive path: {relative}")
    target = base.joinpath(*rel.parts)
    if base.resolve() not in target.resolve().parents:
        raise ValueError(f"Archive path escapes output directory: {relative}")
    return target

def main() -> int:
    total = 0
    for group, spec in SOURCES.items():
        archive = spec["archive"]
        if not archive.is_file():
            raise FileNotFoundError(f"Required source archive missing: {archive}")
        with ZipFile(archive) as zf:
            names = set(zf.namelist())
            dest = OUT / group
            for rel in spec["files"]:
                member = spec["prefix"] + rel
                if member not in names:
                    raise FileNotFoundError(f"Expected entry missing from {archive.name}: {member}")
                target = safe_target(dest, rel)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(zf.read(member))
                print(f"[{group}] {rel}")
                total += 1
    print(f"\nExtracted {total} verified archive entries to: {OUT}")
    print("These are local working copies; do not commit or redistribute them.")
    print("Character FBX files contain the source animation clips listed in the pack README.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
