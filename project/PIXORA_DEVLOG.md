# PIXORA: one-week build log

PIXORA is an offline AI photo platform. It finds photos by what is in them, recognises faces, reads text inside images, finds similar photos and spots duplicates. Later it will also handle satellite imagery and feed a RAG system.

We did not write it from scratch. PIXORA runs on an open-source, self-hosted photo platform (**v3.4.2**, AGPL-3.0), with our own branding, stronger AI models, a test dataset and automated checks.

---

## Day 1: research and plan

- Read `idea.md` and turned it into a short plan (`PIXORA_PLAN.md`).
- Studied how Google Photos and Pinterest work: image embeddings, nearest-neighbour search, face clustering, and "more like this" search.
- Chose the approach:
  - one embedding per image for meaning;
  - facts (EXIF, GPS, OCR text, faces) for exact filters;
  - an AI-written "story" kept as optional extra text.
- Checked satellite TIFFs. They need tiling and GeoTIFF reading, so they come later.
- Set one hard rule: **everything must run offline in production**.
- Drew the architecture diagram (`docs/pixora-architecture.html`).

## Day 2: build or reuse?

- Compared building our own platform with reusing an open-source one. The open-source base already had about 80% of what we need.
- Studied the base platform's source:

  | Part | Technology | What it does |
  |---|---|---|
  | Server | NestJS, Kysely, BullMQ | REST API (291 endpoints) and job queues |
  | Web app | SvelteKit, Svelte 5 | Timeline, search, people, map, albums |
  | Machine learning | Python FastAPI, ONNX Runtime | CLIP search, faces, OCR |
  | Database | Postgres 14 with VectorChord | Vector search over photos, faces and OCR text |
  | Queue | Valkey | Background jobs |

- Wrote `PIXORA_BASE_PLAN.md`: what to reuse as-is, what to extend, and what to add (satellite, RAG, offline maps).
- Installed the REA reverse-engineering skill. It was not needed in the end, because the base platform's full source code is public.

## Day 3: deploy on our machine

- Ran the base platform (v3.4.2) in Docker Desktop (WSL2).
- Ran the ML service on the **RTX 4070** with CUDA, and confirmed the GPU is used.
- Added a `docker-compose.override.yml` for the GPU ML image, our own server image, and a named database volume.
- Created the admin account and checked upload, timeline and search.

## Day 4: branding as PIXORA

- Designed the PIXORA logo in code (`branding/make_logos.py`): an indigo-to-cyan square with a white "P" and an amber pixel.
- Replaced the logos, favicon, app icons, page titles and web manifest.
- Changed the interface strings to "PIXORA".
- Removed the purchase panel and the purchase settings.
- Built our own server image `pixora-server:v3.4.2`. It is the official server image with our web app inside (`pixora-app/pixora-server/build.ps1`).

## Day 5: stronger AI models

| Feature | Default | PIXORA | Why |
|---|---|---|---|
| Context search | ViT-B-32 | **SigLIP 2 SO400M/16 @384** | Much more accurate, and multilingual |
| OCR | PP-OCRv5 mobile | **PP-OCRv5 server** | The mobile model could not read our "AARYA" logo |
| Faces | buffalo_l | buffalo_l | Already strong |
| Duplicates | threshold 0.01 | **0.015** | Measured on real data (see Day 7) |
| Version check | on | **off** | No internet calls |

These settings are applied by `tools/configure.py`, so a new server gets them in one command.

## Day 6: test dataset

Downloaded **173 real photos** into `PIXORA/images/`. Each file has a source, licence and author in `manifest.json`.

| Folder | Count | Source | Used to test |
|---|---|---|---|
| `faces-lfw/` | 96 (8 people × 12) | LFW face dataset | Face recognition, with known answers |
| `nature/` | 50 | Wikimedia Commons | Context search, similar images, map |
| `people/` | 25 | Wikimedia Commons | Search, places, camera filters |
| `duplicates-test/` | 2 | Our own resized copies | Duplicate detection |

- Wikimedia rate-limited full-size downloads, so we used its standard 1920 px images. We then wrote each photo's original camera, date and GPS back from Wikimedia's records.
- Uploaded everything with `tools/upload.py` into 4 albums.

## Day 7: test everything

Wrote `tools/verify.py`. It waits for all AI jobs to finish, then tests every feature through the same API calls the web app makes.

**Result: 24 of 24 checks passed.**

| Feature | Result |
|---|---|
| Face recognition | 8 people found, **100% correct** (12/12 photos each, no mix-ups) |
| Context search | "snow-capped mountains", "a forest", "flowers close up" and "a woman playing tennis" all correct |
| Similar images | A sunset returns sunsets; a Tony Blair photo returns Tony Blair |
| OCR search | "aarya", "documents" and "evidence" found |
| Filename, path, description | All work |
| Map and places | 79 photos on the map, 56 cities |
| Camera, date, media type | All work |
| Duplicates | Both copies grouped with their originals |

Fixes made during testing:
- **Duplicate threshold.** At 0.01, one real duplicate was missed. We measured the distances: true copies sit at 0.004–0.013 and burst shots at 0.017. We set 0.015.
- **Offline install.** We wrote an operations guide (`pixora-app/README.md`) covering rebuild, upgrade, backup, and copying images to an offline machine with `docker save`.

---

## Known limits

- **Letter-spaced headings.** The OCR model joins widely spaced letters, so "THE COMPLETE GUIDE" becomes "THECOMPLETEGUIDE". Normal text works.
- **People listing.** People appear in the People page only after 3 or more photos.
- **Licences.** The base platform is AGPL-3.0, so PIXORA is too. The InsightFace face models are for non-commercial use only. Check both before a commercial release.

## Next steps

1. Satellite support: GeoTIFF reading, tiling and footprints on the map.
2. Offline map tiles. The map currently loads tiles from the internet.
3. A RAG bridge on top of `tools/pixora_client.py`.
4. An AI "story" for each photo from a local vision-language model.
