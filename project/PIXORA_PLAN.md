# PIXORA: One-Week Build Plan

**Offline image search, "more like this", people and satellite tiles in one small engine.**

- Researched: 23 Nov 2026. Sources are numbered `[n]` and listed at the end.
- Architecture diagram: open [docs/pixora-architecture.html](docs/pixora-architecture.html) in a browser.
- Numbers marked **estimate** are rough. Measure them on Day 7.
- Model choices marked **recommendation** are mine. Facts carry a source.

---

## 1. The answer in one minute

| Your question | Short answer |
|---|---|
| Which similarity algorithm? | The same pattern Pinterest and Google Photos use: turn each image into an embedding vector, find nearest neighbours with an HNSW index, then re-rank the top results. |
| Will it work on satellite TIFFs? | Yes, if you cut big GeoTIFFs into tiles, fix bands and 16-bit values first, and add a remote-sensing model for the tiles. |
| Embeddings or a metadata "story"? | Both, with different jobs. Embeddings **find**. File metadata **filters**. The AI story **explains** and feeds the RAG chatbot. AI never writes coordinates, dates or sensor names. |
| Regular photos too? | Same engine. A router sends each file to a photo pipeline or a GeoTIFF pipeline. Both write to the same tables, so one search box covers both. |
| People, like Google Photos? | Face detector, face embedding, incremental clustering, and the user names the clusters. Google, Apple and open-source photo platforms all work this way. |
| Fast? | All AI runs once, at upload. A search is one embedding plus one SQL query (**estimate:** under 100 ms at 1M images). |
| Offline? | Yes. PostgreSQL, the Python models and vLLM are all self-hosted. Model weights are copied in once. |
| Build or reuse? | Build a small engine, but copy a proven open-source architecture. That project is AGPL-3.0, so copy ideas, not code. |

**Best product for this use case (recommendation):** a Python package `pixora`, a FastAPI service around it, PostgreSQL 17 (pgvector + PostGIS + full-text search) as the only database, one GPU worker, and a small web UI. The standalone app and the RAG chatbot call the same API.

---

## 2. Scope: what fits in one week

[idea.md](idea.md) describes a platform that needs 3 to 6 months. One week builds the core that every later feature plugs into.

**In week 1**

- Ingest a folder or uploads: JPEG, PNG, HEIC, WebP, TIFF, GeoTIFF/COG, JPEG2000.
- Text search ("ships near a harbour"), search by uploaded image, "more like this".
- Exact and near-duplicate detection.
- People: face clusters, naming, merging, search by person.
- Filters: file type, date, camera or sensor, GSD, map box, person.
- Satellite tiles with real coordinates.
- Optional AI story per image: caption, tags, objects, OCR text, as JSON.
- REST API, Python SDK, simple web UI, offline Docker bundle.

**Later (Phase 2+, section 14):** object detection and "select the ship" search, segmentation, counting, change detection, PDF/DOCX image extraction, multi-tenancy, TypeScript SDK, 10M+ images.

**Decisions that keep it a one-week project**

- One database. PostgreSQL holds facts, vectors, map footprints, keywords and the job queue. No Qdrant, Redis, Kafka or MinIO in week 1.
- The VLM is an enricher, not the search engine. It never runs during a search.
- No single embedding model is best for every image type. Each model gets its own vector column, and results are merged by rank.
- Counting objects needs a detector, not a VLM. Counting waits for Phase 2.

---

## 3. How the big products do it, and what we copy

| Product | What is public | What we copy |
|---|---|---|
| **Google Photos** | Face Groups work in 3 steps: detect faces, build face models, group similar faces. Users label and merge groups [1]. Google's FaceNet paper maps each face to a 128-d embedding, so "same person" means "small distance" and grouping is plain clustering [2]. Ask Photos: a Gemini agent picks a retrieval tool, vector retrieval extends the existing metadata search, then an answer model reads the returned photos [3][4]. | ML runs at upload. Search is metadata filters plus vector search. An LLM is used only for complex questions. |
| **Apple Photos** (on-device, so offline) | Face **and upper-body** embeddings. A new incremental agglomerative clustering algorithm runs periodically, typically overnight while charging, entirely on the device [5]. | Proof that this quality works offline. Cluster incrementally in a background job. |
| **Pinterest** | Object detection lets users pick one object in a photo as the query (Flashlight, Lens) [6]. One unified visual embedding, trained with multi-task metric learning, can be binarised [7]. Search is candidate generation, then visual re-ranking [8]. Their Manas engine is HNSW-based; at billions of vectors they added quantisation and SSD-based SPANN [9]. Related Pins use user engagement data [10]. | Two-stage retrieval: fast ANN for about 200 candidates, then a precise re-rank. Crop-to-search in Phase 2. Skip the engagement recommender: we have no click data. |
| **Open-source photo platform** (self-hosted Google Photos) | A separate Python FastAPI machine-learning container, Postgres for data, Redis/BullMQ for jobs [11]. CLIP smart search and InsightFace `buffalo_l` faces [12]. Face clustering is derived from DBSCAN, incremental, with 3 faces per core point by default [13]. Duplicate detection uses CLIP embeddings [14]. | The overall shape: API, ML worker, Postgres with vectors. |
| **Ente** (open-source, on-device) | CLIP search and face clustering run on the user's device. Search works without internet [15]. | The same offline principle. |
| **Earth Index / Clay** (satellite) | Cut imagery into chips, embed each chip, and search by example with nearest neighbours. Earth Index publishes 384-d Sentinel-2 embeddings [16][17]. | Tile, embed, k-NN for GeoTIFFs. |

**Production patterns all of them share**

1. Heavy AI at ingest, stored as metadata and vectors. Queries only touch indexes.
2. An async job queue with retries. A file hash makes re-ingest idempotent.
3. Two-stage retrieval: cheap recall, then precise re-rank.
4. Hybrid search: vectors plus keywords plus filters.
5. Versioned embeddings: vectors from two models, or two versions of one model, are not comparable. Store the model name and re-embed in the background when you switch.
6. A fixed test set to prove each change helps.

---

## 4. Algorithms per job

| Job | Algorithm | Notes |
|---|---|---|
| Text to image | Dual encoder (SigLIP 2): text and images share one vector space; cosine similarity | Zero-shot, no labels needed |
| Image to image ("Pinterest similar") | Same vectors, HNSW top 200, then re-rank | Re-rank: exact cosine, small boosts (same person, place, date), MMR so the top 20 are not near-copies |
| "More like these" | Average the vectors of the selected images, search with the average | Simple form of Pinterest's multi-interest idea |
| Exact, resized, re-saved duplicates | sha256 for identical bytes; 64-bit pHash with Hamming distance of 8 or less | Very fast. Catches resize and JPEG re-save |
| Crops and light edits | Embedding cosine similarity of 0.95 or more (tune it) | The open-source platform uses CLIP distance for this [14] |
| Same satellite area, other capture | Footprints intersect (PostGIS) **and** tile vectors are close | Base for change detection later |
| People | Detect, align, 512-d face embedding, quality filter, incremental DBSCAN, user names clusters | Section 7 |
| Names, words, OCR text | PostgreSQL full-text search over the AI story, tags and OCR | Finds exact words that vectors miss |
| Merge result lists | Reciprocal Rank Fusion: score = sum of 1 / (60 + rank) | Scores from different models are not comparable; ranks are |
| Map filter | PostGIS `ST_Intersects(footprint, map_box)` | Only on real coordinates from the file |

---

## 5. Your key questions in detail

### 5.1 Will Pinterest-style similarity work on satellite TIFFs?

Yes, if you follow five rules.

1. **Never load the whole raster.** A 20,000 x 20,000 px scene squeezed into a 384 px model input loses every ship. Read windows with rasterio. Convert files to Cloud Optimized GeoTIFF first, so windowed reads are fast:
   `gdal_translate in.tif out.tif -of COG -co COMPRESS=DEFLATE`
2. **Fix the pixels before the model.** Pick the RGB bands (for example Sentinel-2 B4, B3, B2). Convert 16-bit to 8-bit with a 2 to 98 percentile stretch computed **once per scene**. Per-tile stretching makes neighbouring tiles look different [18]. Mask NoData and skip tiles that are mostly empty.
3. **Tile.** Use 512 px tiles with 64 px overlap at full resolution. Add one 4x downsampled level for "big picture" search, and one thumbnail per scene.
4. **Add a remote-sensing model for tiles.** General models work on RGB aerial images, but remote-sensing models are better. RemoteCLIP reports +9.14 % mean recall on RSITMD and +8.92 % on RSICD over the previous best [19]. Keep SigLIP 2 vectors on tiles too, so one text query searches photos and tiles together.
5. **Store real coordinates for each tile.** Pixel window, then `rasterio.windows.transform`, then corner points, then `rasterio.warp.transform_geom(src.crs, "EPSG:4326", geom)`, then a PostGIS polygon. A hit then shows the exact tile on the map and a box on the full raster.

Multispectral bands, SAR and 10 m Sentinel data need other models: Clay, TerraMind and Prithvi-EO-2.0 (all Apache-2.0 on Hugging Face). That is Phase 2.

### 5.2 Embeddings, or a metadata story for each image?

Use three layers. Each layer has one job.

| Layer | Comes from | Used for | Trust |
|---|---|---|---|
| **Facts** | The file. EXIF: date, GPS, camera. GeoTIFF: CRS, bounds, GSD, bands, data type, NoData, tags, sidecar XML | Exact filters, map | Exact. AI never edits it |
| **Embeddings** | SigLIP 2, the remote-sensing model, the face model | "Find things like this", meaning-based text search, people | Approximate, very fast |
| **AI story** | VLM output saved as JSON: title, caption, tags, objects, OCR text, scene type | Keyword search, explanation in the UI, context for the RAG chatbot | Can be wrong. Store the model name and confidence. Never filter on it for location, date or sensor |

- **Why not story only:** the VLM costs far more per image than an embedding (**estimate:** about 100x). Text cannot capture "looks like this". VLMs miscount objects.
- **Why not embeddings only:** vectors cannot do exact filters, exact names or OCR text. The RAG chatbot needs readable text.

Facts go in `assets` columns and `assets.facts`. AI output goes in `items.ai`. Never mix them. This is how you meet the idea.md rule "never let the vision model hallucinate coordinates, dates or sensors".

### 5.3 Regular photos and satellite images together

One router decides for each file:

- GeoTIFF or JPEG2000 **with a CRS**: GeoTIFF pipeline (tiles and footprints).
- Everything else: photo pipeline. Fix EXIF rotation, read date, GPS and camera, make a thumbnail, compute the SigLIP 2 vector, pHash, faces, and the optional story.
- A plain TIFF without a CRS that is 16-bit or very large: normalise it, then treat it as a photo. Tile it if it is larger than 4,096 px.

Both pipelines write to the same `items` table. Vectors from different models live in different columns with their own indexes. Each query searches each column, and RRF merges the lists.

### 5.4 Fast and accurate

**Fast**

- Do the heavy work once, at ingest.
- Run the GPU in fp16, in batches.
- Use an HNSW index on `halfvec` columns (half the memory of `vector`).
- Put SQL filters inside the vector query. pgvector 0.8+ iterative index scans keep enough hits when filters are strict [20].
- Never call the VLM during a search.

**Accurate**

- Domain model for satellite tiles.
- Two-stage re-rank.
- RRF of vector and keyword results.
- Face quality filter, plus easy merge and rename for users.
- **Measure it.** Build a 50-query test set with expected answers. Score Recall@10 before and after every change.

---

## 6. Recommended stack

| Part | Pick (recommendation) | Licence | Why, or alternative |
|---|---|---|---|
| Image and text vectors (all images) | `google/siglip2-so400m-patch16-384` (1152-d) | Apache-2.0 [21] | Strong zero-shot retrieval. On a CPU-only box: `siglip2-base-patch16-224` (768-d) |
| Satellite tile vectors | RemoteCLIP ViT-L/14 (768-d) | Code Apache-2.0. The Hugging Face weights carry no licence tag; confirm with the authors [22] | Fallback: SigLIP 2 only. Decide on Day 4 by test-set recall |
| Instance-level "same object" matching (optional) | `facebook/dinov2-large` | Apache-2.0 | Usually better than SigLIP for "the same object" matching. Test it on your data |
| Satellite image to image (optional) | DINOv3 ViT-L/16 SAT-493M | Custom licence: **bans ITAR-subject, military, warfare and espionage use**, needs a "Built with DINOv3" notice [23] | Do not use for naval or defence work |
| Faces (internal or research use) | InsightFace `buffalo_l` (SCRFD detector + ArcFace, 512-d) | **Non-commercial research only.** Commercial licence on request [24] | The same models the open-source photo platform uses |
| Faces (commercial use) | YuNet (MIT) + SFace (Apache-2.0), or AuraFace-v1 (Apache-2.0) | [25][26] | AuraFace's authors say it does not match ArcFace accuracy [26] |
| Duplicates | `imagehash` (pHash, dHash) | BSD-2-Clause | `imagededup` (Apache-2.0) adds a CNN method |
| AI story (optional) | `Qwen/Qwen3.5-9B` on vLLM, JSON output | Apache-2.0 | Fallback: `Qwen3-VL-8B-Instruct` (Apache-2.0). Fast bulk captions and OCR: `Florence-2-large` (MIT) |
| Raster input/output | rasterio + GDAL, COG files | BSD / MIT | `rio-tiler` later, for map tiles |
| Database | PostgreSQL 17 + pgvector + PostGIS + built-in full-text search | PostgreSQL licence; PostGIS is GPL-2.0 and runs as a separate server | One database for facts, vectors, geography and keywords. Past about 50M vectors: VectorChord or Qdrant |
| Job queue | A `jobs` table with `SELECT ... FOR UPDATE SKIP LOCKED` | - | No Redis needed in week 1 |
| API and SDK | FastAPI + Pydantic. SDK: a thin `httpx` client | MIT | |
| UI | React + Vite, masonry grid | MIT | |
| Deployment | Docker Compose: `db`, `api`, `worker`, optional `vllm` | - | One A100 40GB server |

**GPU memory (estimate):** all models fit on the A100 40GB together, about 30 GB in total. Cap vLLM at 24 GB with `--gpu-memory-utilization 0.6` (Qwen3.5-9B weights in bf16 are about 18 GB; the rest is cache). SigLIP 2, RemoteCLIP and the face models need about 5 GB with batch activations.

---

## 7. People: the Google Photos part

1. Detect faces (SCRFD or YuNet). Keep faces of at least 40 px with detection score 0.7 or more. Its documentation advises not going below 0.5 [13].
2. Align with the 5 face landmarks. Compute a 512-d embedding and L2-normalise it.
3. For each new face, find neighbours within cosine distance 0.5. Its documentation advises staying between 0.3 and 0.7 [13].
4. If it has enough neighbours (3 by default), it joins their person or starts a new one. If not, it stays unassigned and is retried later. This is incremental DBSCAN, as in the open-source photo platform.
5. Run a full re-cluster every night, like Apple's overnight job [5].
6. Users rename, merge, or remove faces. Named people get a centroid vector; new faces close to a centroid join that person automatically.
7. "Person X at the harbour" is a person filter plus a text vector.

Accuracy comes from a good face model, a quality filter and easy user correction, not from clustering alone.

**Privacy:** face embeddings are biometric personal data in most jurisdictions (for example GDPR in the EU and the DPDP Act in India). Make the feature switchable, and delete a person's data on request.

---

## 8. Data model (minimal)

```sql
CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS postgis;

-- One row per file. Facts come only from the file.
CREATE TABLE assets (
  id          bigserial PRIMARY KEY,
  path        text NOT NULL,
  sha256      text UNIQUE NOT NULL,
  kind        text NOT NULL CHECK (kind IN ('photo', 'geotiff')),
  width int, height int, bands int, dtype text,
  taken_at    timestamptz,                   -- EXIF, GeoTIFF tag or sidecar file
  gps         geography(Point, 4326),        -- photos with GPS
  footprint   geometry(Polygon, 4326),       -- GeoTIFF scene outline
  crs text, gsd_m real, sensor text,
  facts       jsonb NOT NULL DEFAULT '{}',   -- every other value read from the file
  created_at  timestamptz DEFAULT now()
);

-- One row per searchable unit: a whole photo, a satellite tile, or a scene overview.
CREATE TABLE items (
  id          bigserial PRIMARY KEY,
  asset_id    bigint NOT NULL REFERENCES assets ON DELETE CASCADE,
  unit        text NOT NULL CHECK (unit IN ('image', 'tile', 'overview')),
  level       int DEFAULT 0,                 -- 0 = full resolution, 1 = 4x down
  px_window   int[],                         -- col, row, width, height
  footprint   geometry(Polygon, 4326),       -- tile outline, GeoTIFF only
  phash       bigint,
  emb_siglip  halfvec(1152),
  emb_rs      halfvec(768),                  -- satellite tiles only
  ai          jsonb,                         -- AI story: caption, tags, objects, ocr
  ai_model    text,
  search_tsv  tsvector                       -- built from ai, file name and tags
);
CREATE INDEX ON items USING hnsw (emb_siglip halfvec_cosine_ops);
CREATE INDEX ON items USING hnsw (emb_rs halfvec_cosine_ops);
CREATE INDEX ON items USING gist (footprint);
CREATE INDEX ON items USING gin (search_tsv);

CREATE TABLE people (
  id bigserial PRIMARY KEY,
  name text,
  centroid vector(512)
);

CREATE TABLE faces (
  id         bigserial PRIMARY KEY,
  item_id    bigint NOT NULL REFERENCES items ON DELETE CASCADE,
  bbox       int[],
  score      real,
  emb        vector(512),
  person_id  bigint REFERENCES people
);
CREATE INDEX ON faces USING hnsw (emb vector_cosine_ops);

CREATE TABLE jobs (
  id          bigserial PRIMARY KEY,
  asset_id    bigint NOT NULL REFERENCES assets ON DELETE CASCADE,
  step        text NOT NULL,                     -- facts, embed, tiles, faces, story
  status      text NOT NULL DEFAULT 'queued',    -- queued, running, done, failed
  attempts    int DEFAULT 0,
  error       text,
  created_at  timestamptz DEFAULT now()
);
```

---

## 9. How one search runs

Example: text "ships near a harbour", filters: GeoTIFF only, from 2024, inside a map box.

1. Encode the text twice: SigLIP 2 text vector and RemoteCLIP text vector.
2. Run one filtered vector query per vector column (top 200 each).
3. Run one full-text query on `search_tsv` (top 200).
4. Merge the three ranked lists with RRF.
5. Re-rank the top 200: drop near-duplicates, apply MMR for variety, return the top 50.

Vector query (step 2):

```sql
SET hnsw.ef_search = 200;
SET hnsw.iterative_scan = relaxed_order;   -- keeps enough hits when filters are strict

SELECT i.id
FROM items i
JOIN assets a ON a.id = i.asset_id
WHERE a.kind = 'geotiff'
  AND a.taken_at >= '2024-01-01'
  AND ST_Intersects(i.footprint, ST_MakeEnvelope(:west, :south, :east, :north, 4326))
ORDER BY i.emb_siglip <=> :query_vector
LIMIT 200;
```

Merge (step 4):

```python
def rrf(*ranked_id_lists, k=60):
    scores = {}
    for ids in ranked_id_lists:
        for rank, item_id in enumerate(ids, start=1):
            scores[item_id] = scores.get(item_id, 0.0) + 1.0 / (k + rank)
    return sorted(scores, key=scores.get, reverse=True)
```

Search by image works the same way. The query vector comes from the uploaded image, or from the stored vector of an existing item.

---

## 10. The 7-day plan

**Day 0 (half a day, on a machine with internet):** download all models, Python wheels and Docker images. Collect test data: about 2,000 photos with faces and 20 GeoTIFFs, including one large harbour scene. Write 50 test queries with their expected results.

| Day | Build | Done when |
|---|---|---|
| 1 | Repo (`pixora` package + FastAPI). Docker Compose with Postgres 17, pgvector and PostGIS. Schema. Job worker loop. Router. Fact extraction (Pillow EXIF, rasterio). Thumbnails. sha256 and pHash | `pixora ingest ./data` fills `assets` for both kinds. A second run skips known files |
| 2 | SigLIP 2 vectors (batched, fp16). HNSW index. `POST /v1/search` (text) and `POST /v1/similar` (item or upload) | Text and image search work on photos. p95 latency under 100 ms on the test set |
| 3 | GeoTIFF pipeline: COG, scene-level stretch, 512/64 tiles at 2 levels, footprints in PostGIS, tile vectors | "harbour" returns the right tiles, each with a correct map outline |
| 4 | RemoteCLIP tile vectors. RRF across vector columns. Filters: kind, date, map box, camera or sensor, GSD. Duplicates endpoint | Satellite Recall@10 beats Day 3. Resized and re-saved copies are found |
| 5 | Faces: detect, embed, incremental clustering, nightly re-cluster. People endpoints: list, rename, merge | Clean person clusters on the test set. Rename and merge work. "Person + text" search works |
| 6 | Optional VLM story job (JSON schema, low priority). Full-text index and hybrid search. Web UI: search bar, upload, masonry grid, detail panel, similar, people | The demo runs end to end in the browser |
| 7 | Measure: Recall@10, p95 latency, images per hour. Tune thresholds. Offline bundle, README, Python SDK, RAG example | On a fresh machine with no internet, `docker compose up` works and the smoke test passes |

**If you fall behind:** drop the VLM story first. It matters least for search quality.

---

## 11. API (week 1)

| Method | Path | Purpose |
|---|---|---|
| POST | `/v1/assets` | Upload files (multipart). Returns asset IDs and job IDs |
| POST | `/v1/ingest` | Index a folder on the server |
| GET | `/v1/assets/{id}` | Facts, AI story, tiles, faces |
| POST | `/v1/search` | `{text?, image?, filters?, k}` returns ranked items |
| POST | `/v1/similar` | `{item_id or image, k}` returns "more like this" |
| GET | `/v1/assets/{id}/duplicates` | Exact and near duplicates |
| GET, PATCH | `/v1/people`, `/v1/people/{id}` | List people, rename a person |
| POST | `/v1/people/merge` | Merge two clusters |
| GET | `/v1/jobs/{id}` | Ingest progress |

Example (`bbox` is west, south, east, north in degrees):

```json
POST /v1/search
{
  "text": "ships near a harbour",
  "filters": { "kind": ["geotiff"], "date_from": "2024-01-01", "bbox": [10.00, 50.00, 10.20, 50.10] },
  "k": 20
}
```

```json
{
  "results": [
    {
      "item_id": 9812,
      "asset_id": 311,
      "unit": "tile",
      "score": 0.031,
      "thumb_url": "/v1/items/9812/thumb",
      "footprint": { "type": "Polygon", "coordinates": [[[10.01, 50.02], [10.02, 50.02], [10.02, 50.03], [10.01, 50.03], [10.01, 50.02]]] },
      "facts": { "taken_at": "2024-03-02T10:41:00Z", "gsd_m": 0.5, "source": "file" },
      "ai": { "caption": "Two cargo ships berthed at a pier", "source": "model:Qwen3.5-9B" }
    }
  ]
}
```

**Using PIXORA as a part of the RAG chatbot:**

- The chatbot calls `/v1/search` in parallel with its own text retriever and shows both result lists.
- Simpler option: push each image's AI story text, with its `asset_id`, into the RAG text index. Text questions then find images too.
- Inside Python, import the engine directly: `from pixora import Engine`.

---

## 12. Estimates (measure on Day 7)

| Step, on one A100 40GB | Rough speed | 100k images |
|---|---|---|
| Decode and thumbnail (CPU, 16 cores, Pillow draft mode or libvips) | 200 to 800 img/s | 2 to 8 min |
| SigLIP 2 so400m vectors, fp16, 384 px | 200 to 300 img/s | 6 to 8 min |
| Faces (detect and embed) | 100 to 300 img/s | 6 to 17 min |
| One 20,000 x 20,000 px GeoTIFF (about 2,150 tiles, 2 models) | about 1 min per scene | - |
| VLM story, Qwen3.5-9B, about 150 output tokens | 3 to 10 img/s | 3 to 9 hours (run overnight) |
| One search | text encode 10 to 30 ms, HNSW 5 to 20 ms, SQL 10 to 30 ms | under 100 ms p95 |

**Storage:** one 1152-d `halfvec` is 2.3 KB. 1M items need about 2.3 GB of vectors, or about 5 GB with the HNSW index. That fits in RAM on the high-memory server.

---

## 13. Offline production checklist

1. On a machine with internet, download every model: `hf download <model-id> --local-dir models/<name>`.
2. Download all Python wheels: `pip download -r requirements.txt -d wheels/`.
3. Save all Docker images into one file with `docker save`.
4. Copy `models/`, `wheels/` and the image file to the offline server. Run `docker load`.
5. Set `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1`. Load models only from local paths. Start vLLM with a local path: `--model /models/<name>`.
6. Put the worker and the database on an internal Docker network (`internal: true`), so an accidental outbound call fails loudly.
7. Bundle all UI fonts and scripts; use no CDN. For maps, ship an offline basemap file (for example a PMTiles extract), or draw footprints without a basemap.
8. Run the smoke test with the network cable unplugged.

---

## 14. Licences and risks (read before shipping)

This is not legal advice. Have your legal team confirm each licence.

- **InsightFace `buffalo_l`:** non-commercial research only [24].
- **DINOv3:** no ITAR-subject, military, warfare or espionage use, and attribution is required [23]. idea.md mentions naval infrastructure, so treat DINOv3 as excluded unless your legal team clears it.
- **The open-source photo platform and Ente:** AGPL-3.0. If you copy their code, your service must follow the AGPL too.
- **RemoteCLIP weights:** no explicit licence on the weights [22]. GeoRSCLIP weights are tagged only "cc". Ask the authors before commercial use.
- **Ultralytics YOLO (Phase 2 detection):** AGPL-3.0 or a paid licence.
- **Face data:** biometric personal data. Opt-in, deletable, kept on your own servers.
- **VLM output:** it miscounts and invents details. Label it "AI description" in the UI, never "fact".

---

## 15. Existing projects (checked 23 Nov 2026)

| Project | Stars, last commit | Licence | Use it for |
|---|---|---|---|
| [pixora-app/pixora](https://github.com/pixora-app/pixora) | 119.9k, 2026-11-23 | AGPL-3.0 | Reference architecture: ML container, faces, CLIP search, duplicates |
| [ente/ente](https://github.com/ente/ente) | 30.4k, 2026-11-23 | AGPL-3.0 | On-device (offline) CLIP search and face clustering |
| [LibrePhotos/librephotos](https://github.com/LibrePhotos/librephotos) | 8.2k, 2026-11-22 | MIT | Photo manager with faces. MIT, so code can be reused |
| [yurijmikhalevich/rclip](https://github.com/yurijmikhalevich/rclip) | 1.1k, 2026-11-23 | MIT | Minimal offline CLIP search. Roughly our Day 2 |
| [voxel51/fiftyone](https://github.com/voxel51/fiftyone) | 11.3k, 2026-11-21 | Apache-2.0 | Explore datasets, view embeddings, check retrieval quality |
| [rom1504/clip-retrieval](https://github.com/rom1504/clip-retrieval) | 2.8k, 2026-03-28 | MIT | Patterns for bulk embedding and index building |
| [idealo/imagededup](https://github.com/idealo/imagededup) | 5.7k, 2025-08-15 | Apache-2.0 | Duplicate detection (hashes and CNN) |
| [torchgeo/torchgeo](https://github.com/torchgeo/torchgeo) | 4.2k, 2026-11-21 | MIT | Geospatial datasets, samplers, pretrained remote-sensing weights |
| [Clay-foundation/model](https://github.com/Clay-foundation/model) | 634, 2026-05-11 | Apache-2.0 | Multispectral satellite embeddings (Phase 2) |
| [ChenDelong1999/RemoteCLIP](https://github.com/ChenDelong1999/RemoteCLIP) | 608, 2024-06-27 | Apache-2.0 (code) | Satellite text and image vectors. Inactive since 2024 |
| [pgvector/pgvector](https://github.com/pgvector/pgvector) | 23.8k, 2026-11-23 | PostgreSQL | Vector search inside Postgres |
| [qdrant/qdrant](https://github.com/qdrant/qdrant) | 35.7k, 2026-11-22 | Apache-2.0 | Upgrade path for very large collections |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | 97.4k, 2026-11-23 | Apache-2.0 | Serving the VLM |

**Verdict:** I found no project that does photos, people and GeoTIFF tiles together. The open-source photo platform covers photos and people, but not GeoTIFF tiles or a RAG-ready API. That gap is PIXORA's reason to exist.

---

## 16. Phase 2 and later, in order of value

1. **Crop to search:** the user draws a box, the crop is embedded, and the search runs on it. Cheap, and it gives Pinterest Flashlight-style object search.
2. **Object detection for filters** ("at least 3 ships"): open-vocabulary detection for photos (Grounding DINO, OWLv2), and a satellite detector fine-tuned on DOTA or xView with rotated boxes. Store boxes in an `objects` table with their own region vectors.
3. **Document images for RAG:** extract images with PyMuPDF or Docling. Store them as assets with document ID, page, caption and surrounding text.
4. **Change detection:** same footprint, different dates, compare tile vectors.
5. **Natural-language filters:** a small local LLM turns "ships near Port X last March" into filters plus a text query, like Ask Photos.
6. **VLM re-rank on demand:** the VLM answers yes or no on the top 20, only for hard queries.
7. **Scale past about 50M vectors:** VectorChord or Qdrant, plus scalar or binary quantisation. Pinterest cut a 100M-vector HNSW index from 121 GB to 50 GB with scalar quantisation, and recall@100 fell from 93.72 % to 92.92 % [9].

---

## Sources

1. Google Photos Help, Face Groups: https://support.google.com/photos/answer/6128838
2. Schroff et al., FaceNet (2015): https://arxiv.org/abs/1503.03832
3. Google blog, Ask Photos: https://blog.google/products/photos/ask-photos-google-io-2024/
4. 9to5Google, how Ask Photos works: https://9to5google.com/2024/05/25/google-photos-ask-photos-works/
5. Apple ML Research, Recognizing People in Photos Through Private On-Device ML: https://machinelearning.apple.com/research/recognizing-people-photos
6. Zhai et al., Visual Discovery at Pinterest (WWW 2017): https://arxiv.org/abs/1702.04680
7. Zhai et al., Learning a Unified Embedding for Visual Search at Pinterest (KDD 2019): https://arxiv.org/abs/1908.01707
8. Pinterest Engineering, Building Lens Your Look: https://medium.com/@Pinterest_Engineering/building-lens-your-look-unifying-text-and-camera-search-1b2f3ef4e393
9. InfoQ, Pinterest Manas at tens of billions of embeddings (Sep 2026): https://infoq.com/news/2026/09/pinterest-search , and Manas: https://medium.com/pinterest-engineering/manas-a-high-performing-customized-search-system-cf189f6ca40f
10. Related Pins at Pinterest: https://arxiv.org/abs/1702.07969
11. Open-source photo platform: developer architecture docs
12. `buffalo_l` ONNX export used by the open-source photo platform (Hugging Face)
13. Open-source photo platform: facial recognition docs
14. Open-source photo platform: duplicate detection uses CLIP distance (pull request 9540, discussion 11798)
15. Ente machine learning: https://ente.com/help/photos/features/search-and-discovery/machine-learning
16. Earth Genome, Embeddings for all: https://www.earthgenome.org/blog/embeddings-for-all
17. Clay foundation model: https://github.com/Clay-foundation/model
18. GeoSolutions, serving 16-bit satellite GeoTIFFs: https://geoserver.geosolutionsgroup.com/edu/en/raster_data/advanced_gdal/example6.html
19. Liu et al., RemoteCLIP: https://arxiv.org/abs/2306.11029
20. pgvector 0.8.0 release (iterative index scans): https://www.postgresql.org/about/news/pgvector-080-released-2952/
21. SigLIP 2 model card: https://huggingface.co/google/siglip2-so400m-patch16-384
22. RemoteCLIP weights: https://huggingface.co/chendelong/RemoteCLIP
23. DINOv3 licence: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
24. InsightFace README, licence section: https://github.com/deepinsight/insightface
25. OpenCV Zoo, SFace and YuNet: https://github.com/opencv/opencv_zoo
26. AuraFace announcement: https://huggingface.co/blog/isidentical/auraface

Other model cards checked: [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B), [Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct), [Florence-2-large](https://huggingface.co/microsoft/Florence-2-large), [DINOv2-large](https://huggingface.co/facebook/dinov2-large), [TerraMind-1.0-base](https://huggingface.co/ibm-esa-geospatial/TerraMind-1.0-base), [Prithvi-EO-2.0-300M](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M), [Clay](https://huggingface.co/made-with-clay/Clay), [GeoRSCLIP](https://huggingface.co/Zilun/GeoRSCLIP).
