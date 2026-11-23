# PIXORA Base Platform: Reuse Plan

**Decision:** do not build PIXORA from scratch. Run the stock open-source base platform. Add PIXORA features around it through its settings, REST API, plugin system and separate add-on services. Fork its code only when a feature cannot be added any other way.

- Analysed: the upstream source at commit `b4b0f78` (main, 29 Nov 2026), plus its website and documentation.
- Running: the base platform **v3.4.2** (latest stable release, 18 Nov 2026) on this PC, since 30 Nov 2026.
- Folders:
  - [`pixora/`](pixora/): source clone, for reading and future changes.
  - [`pixora-app/`](pixora-app/): the running deployment. See [`pixora-app/README.md`](pixora-app/README.md).

---

## 1. Status: what works now

| Check | Result |
|---|---|
| Containers | `pixora_server`, `pixora_machine_learning`, `pixora_postgres`, `pixora_redis`: all healthy |
| API | `GET /api/server/ping` returns `pong`; version 3.4.2 |
| Web UI | http://localhost:2283 serves the app (HTTP 200). It is waiting for the first admin account |
| ML on GPU | The ML service uses ONNX Runtime with `CUDAExecutionProvider` on the RTX 4070 |
| CLIP (smart search) | `ViT-B-32__openai` text and image embeddings work (512-d). A warm text query takes 24 ms |
| Faces | `buffalo_l` found 8 faces in a group photo, each with a 512-d embedding |
| Model cache | Default CLIP, face and OCR models are downloaded into the `model-cache` Docker volume |
| Resources at idle | Server about 1.1 GB RAM, ML about 2 GB RAM and 3.5 GB GPU memory, Postgres about 0.6 GB |

**Not yet tested:** a full upload through the UI (it needs your admin account), GeoTIFF handling, and offline mode.

**About REA:** the REA skill loads in this session. Its MCP server is registered for this project and reports "Connected", but its tools only appear after Claude Code restarts. The REA skill itself says to skip REA when the full source code is available. The base platform is fully open source, so this analysis read the source directly. REA would help later for closed-source parts: compiled binaries, or a packaged build you cannot get the source for.

---

## 2. How the base platform is built (from the source)

| Part | Path in `pixora/` | Technology | What it does |
|---|---|---|---|
| Server / API | `server/src` | Node.js, NestJS 12, Kysely (SQL), BullMQ jobs, socket.io | 291 REST endpoints: upload, assets, albums, people, search, duplicates, map, tags, users, API keys, OAuth, external libraries, workflows |
| Metadata | `server/src/services/metadata.service.ts` | `exiftool-vendored` | EXIF, GPS, dates, camera, XMP sidecars |
| Thumbnails and video | `media.service.ts`, `transcoding.service.ts` | libvips (sharp), ffmpeg | Previews, thumbnails, video transcoding |
| Web UI | `web/src` | SvelteKit 3, Svelte 5, Tailwind 4, `@pixora/ui`, MapLibre | Timeline, search, people, map, albums, sharing, admin settings |
| ML service | `machine-learning/pixora_ml` | Python 3.12+, FastAPI, ONNX Runtime | One endpoint, `POST /predict`, for three tasks: `clip` (search), `facial-recognition`, `ocr` |
| Database | Docker image `pixora-postgres:14-vectorchord0.4.3` | Postgres 14 + VectorChord | Vector tables `smart_search` (CLIP) and `face_search` (faces), queried with `<=>` |
| Job queue | `valkey:9` | Redis-compatible | Thumbnail, metadata, smart search, face and OCR jobs |
| TypeScript SDK | `packages/sdk` (`@pixora/sdk`) | Generated from `open-api/pixora-openapi-specs.json` | Client for other apps |
| CLI | `packages/cli` | Node.js | Bulk upload with an API key |
| Plugins | `packages/plugin-sdk`, `packages/plugin-core` | WebAssembly via Extism; plugins written in JS/TS | Workflows run on triggers such as `AssetCreate` and `AssetMetadataExtraction` |
| Mobile | `mobile/` | Flutter | Android/iOS backup and browsing |

**Default models** (from `server/src/dtos/config.dto.ts`): CLIP `ViT-B-32__openai`, faces `buffalo_l`, OCR `PP-OCRv5_mobile`. Models download from Hugging Face on first use.

---

## 3. What PIXORA reuses, extends or adds

| Need (from idea.md / PIXORA_PLAN.md) | Base platform already has | PIXORA action |
|---|---|---|
| Natural-language search | Smart search (CLIP) + `POST /search/smart` | **Reuse.** Switch the model to `ViT-SO400M-16-SigLIP2-384__webli` (supported, listed in `docs/docs/features/searching.md`) and re-run the Smart Search job |
| "More like this" | Smart search by an asset's embedding | **Reuse** |
| Duplicates | `GET /duplicates`, based on CLIP distance | **Reuse** |
| People, like Google Photos | Face detection, clustering, naming, merging (`/people`, `/faces`) | **Reuse.** See the licence note in section 5 |
| OCR text search | `ocr` model + OCR service | **Reuse** |
| Filters: date, place, camera, person, type | `POST /search/metadata`, map, places, cities | **Reuse** |
| Upload, albums, tags, sharing, users, auth | All built in | **Reuse** |
| Index existing folders | External libraries (`/libraries`, scan) | **Reuse.** Mount the data folder read-only |
| Pinterest-style UI | Timeline grid, viewer, detail panel, map | **Reuse** now. Brand or restyle later (forking `web/` only) |
| RAG chatbot integration | REST API + API keys; `@pixora/sdk` | **Add** a small PIXORA client: generate a Python client from the OpenAPI spec and call `/search/smart` |
| AI "story" per image (VLM caption JSON) | Not built in | **Add** an add-on service: reads new assets through the API, runs the VLM, writes captions back as the asset description and tags (both are searchable) |
| GeoTIFF / satellite tiles | `.tif` and `.jp2` are accepted as images (`server/src/utils/mime-types.ts`). There is no tiling, no CRS handling and no multi-band handling | **Add** a `pixora-geo` service: tile GeoTIFFs, store footprints in a separate Postgres schema, and register tiles as PIXORA assets with GPS and tags |
| Satellite-specific embeddings | Not built in | **Add** a new model in the PIXORA add-on, or a new `ModelTask` in the ML service (fork of `machine-learning/` only) |
| Auto-actions on upload | Workflows and plugins (`AssetCreate` trigger) | **Use** a WASM plugin to route GeoTIFFs and tag them for the `pixora-geo` service |

**Rule of thumb:** settings first, then API, then plugins, then add-on services, and a fork last. A fork must be merged again with every upstream release.

---

## 4. Next steps, in order

1. **Now (you):** open http://localhost:2283 and create the admin account. Upload 20 to 50 test photos, including some with faces. Check search, people, the map and duplicates.
2. **Better search:** in Administration > Settings > Machine Learning > Smart Search, set `ViT-SO400M-16-SigLIP2-384__webli`. Then run Jobs > Smart Search > All.
3. **GeoTIFF test:** upload 2 or 3 real GeoTIFFs (RGB 8-bit, 16-bit, multi-band). Record what PIXORA does with thumbnails, metadata and search. That result defines the `pixora-geo` scope.
4. **Offline hardening:**
   - Pre-download the SigLIP 2 model (step 2 does it).
   - Turn off Administration > Settings > Server > new version check.
   - Self-host map tiles and set the map style URLs (now OpenFreeMap, which is still online), or disable the map.
   - Save the images with `docker save` for air-gapped servers.
5. **RAG bridge:** create an API key. Generate a Python client from `pixora/open-api/pixora-openapi-specs.json`. Expose `search(text) -> assets + thumbnails` to the chatbot.
6. **Add-on services:** `pixora-geo` (tiling, footprints) and `pixora-story` (VLM captions), as extra containers in `pixora-app/docker-compose.yml`.

---

## 5. Licences and risks

- **The base platform is AGPL-3.0.** Running it unmodified, even internally, needs nothing extra. If you **modify** it (PIXORA does) and let other people use it over a network, you must offer them the source of your modified version. Add-on services that only talk to PIXORA over its API are separate programs. Have your legal team confirm this for your deployment.
- **Face model `buffalo_l` (InsightFace):** the pretrained models are licensed for non-commercial research only. The other face options (`antelopev2`, `buffalo_m`, `buffalo_s`) are InsightFace models too. Commercial use needs an InsightFace licence or a different face model, which means changing the ML service.
- **Online calls in the default setup:** map tiles (OpenFreeMap) and the first-time model download from Hugging Face. The new-version check is turned off. Reverse geocoding uses data bundled in the image and works offline.
- **Main branch vs release:** the source clone is `3.4.0-rc.0` on main; the deployment runs release v3.4.2. Before building any fork, check out the matching tag: `git fetch --depth 1 origin tag v3.4.2`.
