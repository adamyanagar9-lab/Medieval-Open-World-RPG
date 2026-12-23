#!/usr/bin/env python3
"""Extract every root-level model/source ZIP in this repository for local Codex use.

All extracted files go under Assets/Imported/LocalOnly/AllArchives/ and are
git-ignored. Source ZIPs and their licence/attribution notices remain canonical.
Run from the repository root: python Tools/extract_sandbox_assets.py
"""
from pathlib import Path, PurePosixPath
from zipfile import ZipFile
import stat

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Assets" / "Imported" / "LocalOnly" / "AllArchives"
EXCLUDED_DIRS = {".git", ".github", ".venv", "node_modules"}

def safe_destination(base: Path, member: str) -> Path:
    rel = PurePosixPath(member)
    if rel.is_absolute() or not rel.parts or any(p in ("", ".", "..") for p in rel.parts):
        raise ValueError(f"Unsafe ZIP path: {member!r}")
    target = base.joinpath(*rel.parts)
    if base.resolve() not in target.resolve().parents and target.resolve() != base.resolve():
        raise ValueError(f"ZIP path escapes destination: {member!r}")
    return target

def main() -> int:
    archives = sorted(
        p for p in ROOT.glob("*.zip")
        if p.is_file() and not any(part in EXCLUDED_DIRS for part in p.parts)
    )
    if not archives:
        raise FileNotFoundError("No root-level ZIP archives found.")
    total_files = total_bytes = 0
    report = []
    for archive in archives:
        destination = OUT / archive.stem
        destination.mkdir(parents=True, exist_ok=True)
        files = bytes_written = skipped = 0
        with ZipFile(archive) as zf:
            for info in zf.infolist():
                if info.is_dir():
                    continue
                mode = info.external_attr >> 16
                if stat.S_ISLNK(mode):
                    skipped += 1
                    print(f"[SKIP symlink] {archive.name}: {info.filename}")
                    continue
                target = safe_destination(destination, info.filename)
                target.parent.mkdir(parents=True, exist_ok=True)
                data = zf.read(info)
                target.write_bytes(data)
                files += 1
                bytes_written += len(data)
        total_files += files
        total_bytes += bytes_written
        report.append(f"{archive.name}: {files} files, {bytes_written:,} bytes, {skipped} symlinks skipped")
        print(f"[EXTRACTED] {report[-1]} -> {destination.relative_to(ROOT)}")
    report_path = OUT / "EXTRACTION_REPORT.txt"
    report_path.write_text(
        "Local extraction report\n"
        "Source archives remain in repository root. Extracted copies are git-ignored.\n"
        "Do not redistribute extracted third-party assets; follow each included licence.\n\n"
        + "\n".join(report)
        + f"\n\nTOTAL: {len(archives)} archives, {total_files} files, {total_bytes:,} bytes\n",
        encoding="utf-8",
    )
    print(f"\nTOTAL: {len(archives)} archives, {total_files} files, {total_bytes:,} bytes")
    print(f"Report: {report_path.relative_to(ROOT)}")
    print("Do not import duplicate FBX/GLB versions of the same asset; inspect and select the best Roblox-compatible source.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
