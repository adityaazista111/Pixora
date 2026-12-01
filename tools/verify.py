"""End-to-end check of PIXORA features against the test dataset.

Waits for the processing queues to drain, then checks:
  faces       clustering of LFW photos vs ground-truth identities (purity, recall, splits)
  context     smart search (SigLIP 2) with natural-language queries
  similar     "more like this" by image
  ocr         text inside images
  filename / description / path filters
  places      city/country from GPS + map markers
  camera      make/model filters
  date        taken-before/after filters
  media type  images only
  duplicates  known resized/recompressed copies are grouped with their originals
Requests mirror what the web UI sends (MetadataSearchDto / SmartSearchDto fields).
With --name-people, clusters that are >=90% one LFW identity get that name.
"""
from __future__ import annotations

import argparse
import json
import time
from collections import Counter, defaultdict

from pixora_client import ROOT, Pixora

IMAGES = ROOT / "images"
QUEUES = ["metadataExtraction", "thumbnailGeneration", "smartSearch", "faceDetection",
          "facialRecognition", "ocr", "duplicateDetection"]

px = Pixora()
mapping: dict[str, str] = json.loads((IMAGES / "upload-map.json").read_text(encoding="utf-8"))
manifest = {m["path"]: m for m in json.loads((IMAGES / "manifest.json").read_text(encoding="utf-8"))}
by_id = {aid: rel for rel, aid in mapping.items()}
results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str):
    results.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")


def names(items, n=5):
    return [by_id.get(a["id"], a["originalFileName"]) for a in items[:n]]


def wait_for_queues(timeout=3600):
    start = time.time()
    while time.time() - start < timeout:
        q = px.queues()
        busy = {k: v["jobCounts"]["active"] + v["jobCounts"]["waiting"] + v["jobCounts"]["delayed"]
                for k, v in q.items() if k in QUEUES}
        if not any(busy.values()):
            failed = {k: q[k]["jobCounts"]["failed"] for k in QUEUES if q[k]["jobCounts"]["failed"]}
            print("queues idle", "failed:" if failed else "", failed or "")
            return failed
        print("waiting:", {k: v for k, v in busy.items() if v})
        time.sleep(15)
    raise TimeoutError("queues did not drain")


def faces(name_people: bool):
    truth = {aid: manifest[rel]["identity"] for rel, aid in mapping.items() if manifest.get(rel, {}).get("kind") == "face"}
    people = px.get("/people", params={"withHidden": "true", "size": 1000})["people"]
    clusters = {}
    for p in people:
        assets = px.metadata_search(size=1000, personIds=[p["id"]])
        clusters[p["id"]] = (p, [a["id"] for a in assets])
    # identity -> how its photos spread over clusters
    spread = defaultdict(Counter)
    pure, total_in_lfw_clusters = 0, 0
    for pid, (p, ids) in clusters.items():
        labels = Counter(truth[i] for i in ids if i in truth)
        if not labels:
            continue
        top, n = labels.most_common(1)[0]
        pure += n
        total_in_lfw_clusters += sum(labels.values())
        for ident, c in labels.items():
            spread[ident][pid] += c
        if name_people and n / sum(labels.values()) >= 0.9 and p.get("name") != top.replace("_", " "):
            px.put(f"/people/{pid}", {"name": top.replace("_", " ")})
    purity = pure / total_in_lfw_clusters if total_in_lfw_clusters else 0
    per_ident = {}
    for ident in sorted(set(truth.values())):
        n_total = sum(1 for v in truth.values() if v == ident)
        best = max(spread[ident].values(), default=0)
        per_ident[ident] = f"{best}/{n_total} in main cluster, {len(spread[ident])} cluster(s)"
    recall = sum(max(spread[i].values(), default=0) for i in per_ident) / len(truth)
    check("faces: people found", len(clusters) > 0, f"{len(people)} people clusters total")
    check("faces: cluster purity", purity >= 0.95, f"{purity:.1%} of clustered LFW faces sit with their own identity")
    check("faces: identity recall", recall >= 0.85, f"{recall:.1%} of LFW photos land in their identity's main cluster")
    for ident, s in per_ident.items():
        print("   ", ident, "->", s)
    return clusters


def searches():
    # Context (SigLIP 2)
    for q, want in [("snow-capped mountains", "nature"), ("a forest", "nature"), ("flowers close up", "nature"),
                    ("a woman playing tennis", "faces-lfw/Serena_Williams|faces-lfw/Jennifer_Capriati"),
                    ("portrait of a person", "people|faces-lfw")]:
        top = names(px.smart_search(q, size=5))
        hit = any(any(w in t for w in want.split("|")) for t in top[:3])
        check(f"context '{q}'", hit, ", ".join(t.split("/")[-1][:40] for t in top[:3]))
    # Similar images
    land = next(rel for rel in mapping if rel.startswith("nature/landscapes"))
    top = names(px.smart_search(query_asset_id=mapping[land], size=6), n=6)[1:6]
    check("similar: landscape", sum(t.startswith(("nature", "duplicates-test")) for t in top) >= 4, ", ".join(t.split("/")[-1][:35] for t in top))
    face = next(rel for rel in mapping if rel.startswith("faces-lfw/Tony_Blair"))
    top = names(px.smart_search(query_asset_id=mapping[face], size=6), n=6)[1:6]
    check("similar: face photo", sum(t.startswith("faces-lfw") for t in top) >= 4, ", ".join(t.split("/")[-1][:35] for t in top))
    # OCR (existing AARYA logo + slide)
    for word in ["aarya", "documents", "evidence"]:
        items = px.metadata_search(ocr=word)
        check(f"ocr '{word}'", len(items) > 0, ", ".join(a["originalFileName"] for a in items[:3]) or "no hits")
    # File name / path / description
    items = px.metadata_search(originalFileName="Serena")
    check("filename 'Serena'", len(items) >= 10, f"{len(items)} hits")
    items = px.metadata_search(originalPath="library")
    check("full path 'library'", len(items) > 0, f"{len(items)} hits")
    target = mapping[next(rel for rel in mapping if rel.startswith("people/"))]
    px.put(f"/assets/{target}", {"description": "pixora test description: harbour festival"})
    items = px.metadata_search(description="harbour festival")
    check("description", any(a["id"] == target for a in items), f"{len(items)} hits")
    # Places / map
    markers = px.get("/map/markers")
    cities = px.get("/search/cities")
    check("map markers (GPS)", len(markers) > 0, f"{len(markers)} assets with coordinates")
    if cities:
        c = cities[0]["exifInfo"]
        items = px.metadata_search(city=c["city"], country=c["country"])
        check("places filter", len(items) > 0, f"{c['city']}, {c['country']}: {len(items)} hits; {len(cities)} cities known")
    else:
        check("places filter", False, "no reverse-geocoded cities")
    # Camera
    makes = Counter(m.get("exif_make") for m in manifest.values() if m.get("exif_make"))
    if makes:
        make = makes.most_common(1)[0][0]
        items = px.metadata_search(make=make)
        check("camera make filter", len(items) > 0, f"make={make}: {len(items)} hits")
    # Date
    items = px.metadata_search(takenBefore="2015-01-01T00:00:00.000Z", size=200)
    items2 = px.metadata_search(takenAfter="2015-01-01T00:00:00.000Z", size=200)
    check("date filters", len(items) + len(items2) > 0, f"before 2015: {len(items)}, after: {len(items2)}")
    # Media type
    items = px.metadata_search(type="IMAGE", size=500)
    check("media type IMAGE", len(items) >= len(mapping), f"{len(items)} images")


def duplicates():
    groups = px.get("/duplicates")
    grouped = [{by_id.get(a["id"], a["originalFileName"]) for a in g["assets"]} for g in groups]
    for rel, m in manifest.items():
        if m.get("kind") == "duplicate":
            ok = any(rel in g and m["duplicate_of"] in g for g in grouped)
            check(f"duplicate {rel.split('/')[-1][:40]}", ok, "grouped with original" if ok else "not grouped")
    print("    duplicate groups:", len(groups))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--name-people", action="store_true")
    ap.add_argument("--no-wait", action="store_true")
    a = ap.parse_args()
    failed = {} if a.no_wait else wait_for_queues()
    check("processing queues", not failed, f"failed jobs: {failed}" if failed else "all jobs completed")
    faces(a.name_people)
    searches()
    duplicates()
    n_ok = sum(ok for _, ok, _ in results)
    print(f"\n{n_ok}/{len(results)} checks passed")
    (IMAGES / "verify-report.json").write_text(json.dumps([{"check": c, "ok": o, "detail": d} for c, o, d in results], indent=1), encoding="utf-8")
