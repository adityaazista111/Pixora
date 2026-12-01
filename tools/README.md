# PIXORA tools

Scripts that drive the local PIXORA server through its REST API.
They read the API key from `../pixora-app/secrets/pixora-admin-api-key.txt`, or from the `PIXORA_API_KEY` environment variable.

| Script | What it does |
|---|---|
| `pixora_client.py` | Small API client (`Pixora().smart_search(...)`, `.metadata_search(...)`, `.run_job(...)`). Base for the RAG bridge |
| `configure.py` | Applies the ML settings: SigLIP 2 smart search, `PP-OCRv5_server` OCR, `buffalo_l` faces, duplicate threshold 0.015, version check off |
| `fetch_dataset.py` | Downloads the test set into `../images/` (LFW faces and Wikimedia Commons nature/people photos) and writes `manifest.json` with source, licence and author |
| `upload.py` | Uploads `../images/` and files each folder into an album; writes `upload-map.json` |
| `verify.py` | Waits for processing, then tests faces against LFW ground truth, every search filter, similar images and duplicates; writes `verify-report.json`. Add `--name-people` to name verified clusters |

Run order for a fresh server:

```powershell
python configure.py
python fetch_dataset.py
python upload.py
python verify.py --name-people
```

On Windows, set `PYTHONIOENCODING=utf-8` first, because some file names contain non-ASCII characters.
