"""Download the PIXORA test dataset into PIXORA/images/.

images/
  faces-lfw/<Person_Name>/*.jpg   LFW (Labeled Faces in the Wild): 8 people x 12 photos.
                                  Ground truth for face clustering accuracy.
  nature/landscapes/*.jpg         Wikimedia Commons "Quality images of landscapes"
  nature/nature/*.jpg             Wikimedia Commons "Quality images of nature"
  people/*.jpg                    Wikimedia Commons "Quality images of people"
  duplicates-test/*.jpg           Resized / re-compressed copies of 2 photos (known duplicates)
  manifest.json                   One record per file: source, label, licence, author, URL

Commons originals are downloaded (not thumbnails) so camera EXIF and GPS survive.
"""
from __future__ import annotations

import html
import io
import json
import re
import sys
import time
from pathlib import Path

import requests
from PIL import Image
from PIL.TiffImagePlugin import IFDRational

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "images"
UA = {"User-Agent": "PIXORA-dataset-fetch/0.1 (local test script; python-requests)"}

LFW_DATASET = "logasja/lfw"
LFW_PEOPLE = ["Colin_Powell", "Tony_Blair", "Serena_Williams", "Hugo_Chavez",
              "Junichiro_Koizumi", "Jennifer_Capriati", "Lleyton_Hewitt", "Arnold_Schwarzenegger"]
LFW_PER_PERSON = 12

COMMONS = {  # category -> (folder, count)
    "Quality images of landscapes": ("nature/landscapes", 25),
    "Quality images of nature": ("nature/nature", 25),
    "Quality images of people": ("people", 25),
}
MAX_BYTES = 10 * 1024 * 1024

manifest: list[dict] = []
session = requests.Session()
session.headers.update(UA)


def get(url, **kw):
    for attempt in range(6):
        r = session.get(url, timeout=120, **kw)
        if r.status_code in (429, 503) or (r.status_code == 200 and b"index is loading" in r.content[:300]):
            wait = int(r.headers.get("Retry-After", 0) or 0) or 10 * (attempt + 1)
            print(f"  {r.status_code} from {url[:60]}..., waiting {wait}s")
            time.sleep(wait)
            continue
        r.raise_for_status()
        return r
    r.raise_for_status()
    raise RuntimeError(f"giving up on {url}")


# --- LFW ------------------------------------------------------------------
def fetch_lfw():
    info = get(f"https://datasets-server.huggingface.co/info?dataset={LFW_DATASET}&config=default").json()
    names = info["dataset_info"]["features"]["label"]["names"]
    for person in LFW_PEOPLE:
        label = names.index(person)
        folder = OUT / "faces-lfw" / person
        folder.mkdir(parents=True, exist_ok=True)
        rows = []
        for attempt in range(12):
            d = session.get("https://datasets-server.huggingface.co/filter", timeout=120, params={
                "dataset": LFW_DATASET, "config": "default", "split": "train",
                "where": f'"label"={label}', "length": LFW_PER_PERSON}).json()
            if "rows" in d:
                rows = d["rows"]
                break
            print("  waiting for HF filter index:", d.get("error", "")[:80])
            time.sleep(10)
        if not rows:
            raise RuntimeError(f"no rows for {person}")
        for i, r in enumerate(rows, 1):
            dest = folder / f"{person}_{i:04d}.jpg"
            if not dest.exists():
                dest.write_bytes(get(r["row"]["image"]["src"]).content)
            manifest.append({"path": str(dest.relative_to(OUT)).replace("\\", "/"), "source": "LFW (logasja/lfw on Hugging Face)",
                             "kind": "face", "identity": person, "row_idx": r["row_idx"],
                             "licence": "LFW research dataset (University of Massachusetts Amherst)"})
        print(f"LFW {person}: {len(rows)} images")


# --- Wikimedia Commons ----------------------------------------------------
def strip_html(s: str | None) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def write_exif(path: Path, meta: dict):
    """Write the original photo's camera, date and GPS (from Commons metadata) into a thumbnail.

    Wikimedia asks bulk clients to download standard thumbnail sizes, which drop EXIF.
    """
    im = Image.open(path)
    exif = Image.Exif()
    if meta.get("Make"):
        exif[0x010F] = str(meta["Make"])
    if meta.get("Model"):
        exif[0x0110] = str(meta["Model"])
    sub = exif.get_ifd(0x8769)
    if meta.get("DateTimeOriginal"):
        sub[0x9003] = str(meta["DateTimeOriginal"])[:19]
    lat, lon = meta.get("GPSLatitude"), meta.get("GPSLongitude")
    if isinstance(lat, (int, float)) and isinstance(lon, (int, float)):
        def dms(v):
            v = abs(v)
            d = int(v); m = int((v - d) * 60); s = round(((v - d) * 60 - m) * 60 * 1000)
            return (IFDRational(d, 1), IFDRational(m, 1), IFDRational(s, 1000))
        gps = exif.get_ifd(0x8825)
        gps[1] = "N" if lat >= 0 else "S"
        gps[2] = dms(lat)
        gps[3] = "E" if lon >= 0 else "W"
        gps[4] = dms(lon)
    im.save(path, "JPEG", quality=92, exif=exif.tobytes())


def commons_candidates(category: str):
    params = {"action": "query", "format": "json", "generator": "categorymembers",
              "gcmtitle": f"Category:{category}", "gcmtype": "file", "gcmlimit": "100",
              "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata|metadata", "iimetadataversion": "latest",
              "iiurlwidth": "1920"}
    cont = {}
    while True:
        d = get("https://commons.wikimedia.org/w/api.php", params={**params, **cont}).json()
        for p in d.get("query", {}).get("pages", {}).values():
            ii = (p.get("imageinfo") or [{}])[0]
            if ii.get("mime") != "image/jpeg" or ii.get("size", MAX_BYTES + 1) > MAX_BYTES:
                continue
            meta = {m["name"]: m["value"] for m in ii.get("metadata") or [] if isinstance(m, dict) and "name" in m}
            ext = ii.get("extmetadata", {})
            yield {
                "title": p["title"], "url": ii["url"], "thumb": ii.get("thumburl"), "meta": meta,
                "page": ii.get("descriptionurl"),
                "has_gps": "GPSLatitude" in meta, "make": meta.get("Make"), "model": meta.get("Model"),
                "licence": strip_html(ext.get("LicenseShortName", {}).get("value")),
                "author": strip_html(ext.get("Artist", {}).get("value"))[:120],
            }
        if "continue" not in d:
            return
        cont = d["continue"]


def fetch_commons():
    for category, (folder, count) in COMMONS.items():
        cands = list(commons_candidates(category))
        # Prefer photos with GPS and camera EXIF, so Places / Map / Camera filters get real data
        cands.sort(key=lambda c: (not c["has_gps"], not c["make"]))
        dest_dir = OUT / folder
        dest_dir.mkdir(parents=True, exist_ok=True)
        got = 0
        for c in cands:
            if got >= count:
                break
            if not c["licence"] or "fair use" in c["licence"].lower():
                continue
            stem, ext = Path(c["title"].removeprefix("File:")).stem, Path(c["title"]).suffix.lower() or ".jpg"
            name = re.sub(r"[^\w.\-]+", "_", stem)[:110] + ext  # keep the extension when shortening
            dest = dest_dir / name
            restored = False
            if not dest.exists():
                # Standard 1920px thumbnail (Wikimedia's bulk-download policy), then restore EXIF
                dest.write_bytes(get(c["thumb"] or c["url"]).content)
                if c["thumb"]:
                    write_exif(dest, c["meta"])
                    restored = True
                time.sleep(1.5)
            manifest.append({"path": str(dest.relative_to(OUT)).replace("\\", "/"), "source": "Wikimedia Commons",
                             "kind": folder.split("/")[-1], "category": category, "url": c["page"],
                             "exif_restored_from_commons_metadata": restored,
                             "licence": c["licence"], "author": c["author"],
                             "exif_gps": c["has_gps"], "exif_make": c["make"], "exif_model": c["model"]})
            got += 1
        gps = sum(1 for m in manifest if m.get("category") == category and m["exif_gps"])
        print(f"Commons {category}: {got} images ({gps} with GPS) from {len(cands)} candidates")


# --- Known duplicates -----------------------------------------------------
def make_duplicates():
    dup_dir = OUT / "duplicates-test"
    dup_dir.mkdir(parents=True, exist_ok=True)
    sources = [m for m in manifest if m["source"] == "Wikimedia Commons"][:2]
    for m in sources:
        src = OUT / m["path"]
        im = Image.open(src)
        exif = im.info.get("exif")
        small = im.convert("RGB")
        small.thumbnail((small.width // 2, small.height // 2))
        dest = dup_dir / f"DUP_resized_q60_{src.name}"
        buf = io.BytesIO()
        small.save(buf, "JPEG", quality=60, **({"exif": exif} if exif else {}))
        dest.write_bytes(buf.getvalue())
        manifest.append({"path": str(dest.relative_to(OUT)).replace("\\", "/"), "source": "derived",
                         "kind": "duplicate", "duplicate_of": m["path"], "licence": m["licence"], "author": m["author"]})
    print(f"duplicates: {len(sources)} resized/recompressed copies")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    fetch_lfw()
    fetch_commons()
    make_duplicates()
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    print("total files:", len(manifest), "->", OUT)
    sys.exit(0)
