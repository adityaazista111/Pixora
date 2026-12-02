<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="branding/out/pixora-stacked-dark.svg">
    <img src="branding/out/pixora-stacked-light.svg" width="220" alt="PIXORA">
  </picture>
</p>

<h3 align="center">Offline AI photo platform: find any photo by what is in it</h3>

<p align="center">
  <img src="https://img.shields.io/badge/version-v3.4.2-4251B0?style=flat-square" alt="version v3.4.2">
  <img src="https://img.shields.io/badge/license-AGPL--3.0-3F51B5?style=flat-square" alt="AGPL-3.0">
  <img src="https://img.shields.io/badge/runs-offline-18C249?style=flat-square" alt="runs offline">
  <img src="https://img.shields.io/badge/GPU-NVIDIA%20CUDA-76B900?style=flat-square" alt="NVIDIA CUDA">
</p>

PIXORA is a self-hosted photo and video platform with AI search. Type what you are looking for, such as "ships near a harbour" or "a woman playing tennis", and PIXORA finds the matching photos. It also recognises faces, reads text inside images, finds similar photos and duplicates, and shows every geotagged photo on a 3D globe.

Everything runs on your own server, including the AI models. No photo or search query leaves the machine. The only exception is the map tiles; see [Offline use](#offline-use).

PIXORA is built on an open-source self-hosted photo platform (v3.4.2, AGPL-3.0), with its own branding, stronger AI models, search improvements and deployment tooling.

## Features

| Feature | How it works |
|---|---|
| **Smart search** | Describe a scene in plain words, in any language. Uses SigLIP 2 SO400M embeddings and vector search in Postgres. |
| **Similarity score** | Hover a search result to see its score (green: strong, amber: partial, grey: weak). Unrelated results are hidden by a configurable distance cut-off. |
| **Face recognition** | Finds faces, groups them into people and lets you name them. |
| **Text in images (OCR)** | Search for words that appear inside photos, such as signs, documents and logos. |
| **Similar photos** | "More like this" from any photo. |
| **Duplicate detection** | Groups true copies, tuned on real data so burst shots are not flagged. |
| **Map** | Every photo with GPS on an interactive globe, with clusters and a timeline panel. |
| **Metadata filters** | Camera, lens, date, place, file type, albums, people and tags. |
| **Library** | Albums, sharing, favourites, archive, locked folder, memories and trash. |
| **Apps** | Web app and a Flutter mobile app (Android and iOS) with background backup. |

## Architecture

```mermaid
flowchart LR
  U[Users<br/>browser / mobile] -->|HTTPS| W[Web app<br/>SvelteKit]
  W -->|REST + WebSocket| S[PIXORA Server<br/>NestJS :2283]
  S -->|enqueue| Q[(Valkey<br/>BullMQ jobs)]
  Q --> J[Job workers<br/>thumbnails · EXIF · ML]
  J -->|/predict| M[ML service<br/>FastAPI · ONNX · CUDA]
  M --> C[(Model cache<br/>SigLIP 2 · buffalo_l · PP-OCRv5)]
  S -->|SQL + vector search| P[(Postgres 14<br/>VectorChord)]
  J --> P
  S --> F[(Media storage<br/>/data)]
  J --> F
```

The server image holds the API, the background job workers and the built web app. An animated, explorable version of this diagram is in [`project/architecture/`](project/architecture/): open `pixora-architecture.html`, or play `pixora-architecture.webm`.

| Part | Technology |
|---|---|
| Server | NestJS, Kysely, BullMQ |
| Web app | SvelteKit, Svelte 5, Tailwind CSS, MapLibre |
| Mobile app | Flutter |
| Machine learning | Python, FastAPI, ONNX Runtime with CUDA |
| Database | Postgres 14 with VectorChord (vector index) |
| Job queue | Valkey 9 |

## AI models

| Task | Model |
|---|---|
| Smart search, similar photos, duplicates | SigLIP 2 SO400M/16 @384 (`ViT-SO400M-16-SigLIP2-384__webli`) |
| Face detection and recognition | InsightFace `buffalo_l` |
| Text in images | PaddleOCR `PP-OCRv5_server` |

Default thresholds: search distance cut-off **0.95** (0.94 is stricter, 0 turns it off) and duplicate distance **0.015**. Both can be changed in **Administration → Settings → Machine Learning**.

> [!IMPORTANT]
> The InsightFace `buffalo_l` models are licensed for non-commercial use only. Check this before any commercial use.

## Quick start

**You need:** Docker with Docker Compose, an NVIDIA GPU with the NVIDIA Container Toolkit (on Windows, Docker Desktop with WSL2), and about 16 GB of RAM.

1. Build the images. This builds `pixora-server:v3.4.2` and `pixora-machine-learning:v3.4.2-cuda` from this repository:

   ```powershell
   powershell -File deploy\build\build.ps1
   ```

2. Create the settings file, then change `DB_PASSWORD` in it:

   ```powershell
   cd deploy
   copy example.env .env
   ```

3. Start the 4 services:

   ```powershell
   docker compose up -d
   docker compose ps     # all 4 should become "healthy"
   ```

4. Open http://localhost:2283 and create the admin account.

5. Optional: apply the PIXORA AI settings (SigLIP 2, `PP-OCRv5_server`, duplicate threshold, search cut-off). Create an API key in **Account Settings → API Keys**, then run the following. See [`tools/README.md`](tools/README.md) for the other scripts.

   ```powershell
   $env:PIXORA_API_KEY = "<your API key>"
   python tools\configure.py
   ```

The ML service loads each model into the model cache the first time it is needed. Once the cache is filled, PIXORA works without internet. See "Models" in [`deploy/README.md`](deploy/README.md) for where models come from. [`deploy/README.md`](deploy/README.md) covers the base images, backups, rebuilds and moving PIXORA to an offline server with `docker save`.

## Offline use

PIXORA is built to run in production without internet: images are built locally, models are cached, and the online version check is off. One exception remains: the map loads its tiles from OpenFreeMap. For a fully offline map, host vector tiles locally and set the map style URLs in **Administration → Settings → Map**.

## Repository layout

| Folder | Contents |
|---|---|
| `server/` | NestJS API and background job workers |
| `web/` | SvelteKit web app |
| `mobile/` | Flutter mobile app |
| `machine-learning/` | ML service: smart search, faces and OCR |
| `open-api/`, `packages/` | OpenAPI spec, the generated TypeScript SDK and shared packages |
| `deploy/` | Docker Compose stack, GPU settings and the image build script |
| `tools/` | Python scripts to configure, load test data, verify features and publish |
| `branding/` | PIXORA logo generator and icons |
| `project/` | Product idea, plans, build log and the architecture animation |
| `docs/`, `e2e/`, `i18n/` | Documentation site, end-to-end tests and translations |

## Roadmap

- Satellite imagery: GeoTIFF tiling, footprints on the map and remote-sensing search and counting.
- Offline map tiles.
- A RAG bridge so other systems can query the photo library.
- An AI-written description for each photo from a local vision-language model.

## License

PIXORA is licensed under the [GNU AGPL v3](LICENSE), the same licence as the platform it is built on. Third-party components keep their own licences; see `vendor/*/LICENSE` and `machine-learning/vendor/`.
