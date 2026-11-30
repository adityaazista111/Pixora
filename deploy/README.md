# PIXORA deployment

PIXORA v3.4.2 on Docker Desktop (Windows, WSL2), with GPU machine learning on the NVIDIA RTX 4070.
All images are built or tagged locally from `../pixora`; nothing is pulled at start-up.

## Files

| File | Purpose |
|---|---|
| `docker-compose.yml` | The 4 services: `pixora-server`, `pixora-machine-learning` (CUDA), `redis` (Valkey), `database` (Postgres) |
| `hwaccel.ml.yml`, `hwaccel.transcoding.yml` | GPU snippets (`cuda` is used for machine learning) |
| `.env` | Image tag, paths, database name and password (generated). **Keep it private** |
| `build/build.ps1` | Builds `pixora-server` and `pixora-machine-learning` from `../pixora` |
| `library/` | Uploaded originals, thumbnails, encoded videos, database dumps |
| `secrets/` | Local API key for the scripts in `../tools` |

## Images

| Image | Where it comes from |
|---|---|
| `pixora-server:v3.4.2` | `build\build.ps1` (server, web UI, CLI, plugins) |
| `pixora-machine-learning:v3.4.2-cuda` | `build\build.ps1` |
| `pixora-postgres:14-vectorchord0.4.3-pgvectors0.2.0` | Postgres 14 with VectorChord, tagged locally |
| `valkey/valkey:9` | Docker Hub, pinned by digest |

The server build starts from two base images tagged locally as `pixora-base-server-dev:202610291416` and `pixora-base-server-prod:202610291416`. Keep them (or a `docker save` of them) to rebuild offline.

## Rebuild after a code change

```powershell
powershell -File build\build.ps1
docker compose up -d
```

## Commands (run in this folder)

```powershell
docker compose up -d                  # start
docker compose ps                     # status (all 4 should be "healthy")
docker compose logs -f pixora-server  # server logs
docker compose down                   # stop (data is kept)
```

Open http://localhost:2283.

Postgres data lives in the Docker volume `pixora_pixora-pgdata`. Downloaded models live in `pixora_model-cache`.

## Models

All models in use are already in `pixora_model-cache`: SigLIP 2 (smart search), `PP-OCRv5_server` (OCR) and `buffalo_l` (faces).
Switching to a model that is not cached needs a download. The ML service fetches models from the Hugging Face organisation named in `machine-learning/pixora_ml/schemas.py`, so set that to an organisation that hosts the model, or copy the model folder into the cache by hand.

## Back up

- Back up `library/` and a database dump: `docker exec pixora_postgres pg_dumpall -U postgres > pixora-db.sql`.
- PIXORA also writes automatic database dumps into `library/backups/`.

## Offline transfer

```powershell
docker save -o pixora-images.tar `
  pixora-server:v3.4.2 `
  pixora-machine-learning:v3.4.2-cuda `
  pixora-postgres:14-vectorchord0.4.3-pgvectors0.2.0 `
  valkey/valkey@sha256:418652cfb58ef879d4978c33553735d7147016032d5aefaa14c828e611eb9dfd
```

Copy this folder, the tar file and the `pixora_model-cache` volume contents to the target server. Run `docker load -i pixora-images.tar`, then `docker compose up -d`.

The map uses OpenFreeMap vector tiles, which need internet. For a fully offline map, host tiles locally and set the map style URLs in Administration → Settings → Map.
