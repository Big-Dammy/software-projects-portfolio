"""File automation: organise a folder by type and find duplicates.

Dry-run by default: nothing is moved unless apply=True / --apply.
"""
from __future__ import annotations
import argparse, hashlib, shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".md", ".xlsx", ".pptx", ".csv"},
    "Audio": {".mp3", ".wav", ".m4a"},
    "Video": {".mp4", ".mov", ".mkv"},
    "Archives": {".zip", ".tar", ".gz", ".rar"},
    "Code": {".py", ".js", ".html", ".css", ".json"},
}

def category_for(path):
    ext = Path(path).suffix.lower()
    for name, exts in CATEGORIES.items():
        if ext in exts: return name
    return "Other"

def plan(folder):
    folder = Path(folder)
    return [(p, folder / category_for(p) / p.name)
            for p in sorted(folder.iterdir()) if p.is_file()]

def organise(folder, apply=False):
    moves = plan(folder)
    if apply:
        for src, dst in moves:
            dst.parent.mkdir(exist_ok=True)
            if not dst.exists(): shutil.move(str(src), str(dst))
    return moves

def find_duplicates(folder):
    """Group files by SHA-256 content hash; return groups with >1 file."""
    by_hash = {}
    for p in Path(folder).rglob("*"):
        if p.is_file():
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            by_hash.setdefault(h, []).append(str(p))
    return [sorted(v) for v in by_hash.values() if len(v) > 1]

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder")
    ap.add_argument("--apply", action="store_true", help="actually move files")
    ap.add_argument("--duplicates", action="store_true", help="report duplicate files")
    args = ap.parse_args()
    if args.duplicates:
        for group in find_duplicates(args.folder): print("DUPLICATE:", group)
    for src, dst in organise(args.folder, apply=args.apply):
        print(("MOVED " if args.apply else "WOULD MOVE ") + f"{src.name} -> {dst.parent.name}/")
