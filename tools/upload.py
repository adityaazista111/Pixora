"""Upload PIXORA/images/ into PIXORA and file each folder into an album.

Writes images/upload-map.json: relative path -> asset id (used by verify.py).
Re-running is safe: the server answers "duplicate" for files it already has (same checksum).
"""
from __future__ import annotations

import json
import mimetypes
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

from pixora_client import ROOT, Pixora

IMAGES = ROOT / "images"
ALBUMS = {  # top-level folder -> album name
    "faces-lfw": "Faces (LFW test set)",
    "nature": "Nature",
    "people": "People",
    "duplicates-test": "Duplicates test",
}
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".tif", ".tiff", ".gif"}

px = Pixora()


def upload(path: Path) -> tuple[str, str, str]:
    mtime = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc).isoformat()
    with path.open("rb") as f:
        r = px.s.post(px.base + "/assets", timeout=300,
                      files={"assetData": (path.name, f, mimetypes.guess_type(path.name)[0] or "application/octet-stream")},
                      data={"fileCreatedAt": mtime, "fileModifiedAt": mtime, "filename": path.name})
    r.raise_for_status()
    d = r.json()
    return str(path.relative_to(IMAGES)).replace("\\", "/"), d["id"], d["status"]


def main():
    files = sorted(p for p in IMAGES.rglob("*") if p.suffix.lower() in EXTS)
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(upload, files))
    mapping = {rel: aid for rel, aid, _ in results}
    created = sum(1 for *_, st in results if st == "created")
    print(f"uploaded {len(results)} files: {created} new, {len(results) - created} already present")

    existing = {a["albumName"]: a["id"] for a in px.get("/albums")}
    for folder, name in ALBUMS.items():
        ids = [aid for rel, aid in mapping.items() if rel.split("/")[0] == folder]
        if not ids:
            continue
        album_id = existing.get(name) or px.post("/albums", {"albumName": name, "description": f"PIXORA test data: images/{folder}"})["id"]
        px.put(f"/albums/{album_id}/assets", {"ids": ids})
        print(f"album '{name}': {len(ids)} assets")

    (IMAGES / "upload-map.json").write_text(json.dumps(mapping, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
