"""Minimal client for the PIXORA REST API.

Reads the API key from pixora-app/secrets/pixora-admin-api-key.txt unless
PIXORA_API_KEY is set. Base URL defaults to http://localhost:2283/api.
"""
from __future__ import annotations

import os
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
KEY_FILE = ROOT / "pixora-app" / "secrets" / "pixora-admin-api-key.txt"


class Pixora:
    def __init__(self, base_url: str | None = None, api_key: str | None = None):
        self.base = (base_url or os.environ.get("PIXORA_URL", "http://localhost:2283")).rstrip("/") + "/api"
        key = api_key or os.environ.get("PIXORA_API_KEY") or KEY_FILE.read_text(encoding="utf-8").strip()
        self.s = requests.Session()
        self.s.headers.update({"x-api-key": key, "Accept": "application/json"})

    def _req(self, method: str, path: str, **kw):
        r = self.s.request(method, self.base + path, timeout=kw.pop("timeout", 120), **kw)
        if r.status_code >= 400:
            raise RuntimeError(f"{method} {path} -> {r.status_code}: {r.text[:500]}")
        return r.json() if r.content and "json" in r.headers.get("content-type", "") else None

    def get(self, path, **kw):
        return self._req("GET", path, **kw)

    def post(self, path, json=None, **kw):
        return self._req("POST", path, json=json, **kw)

    def put(self, path, json=None, **kw):
        return self._req("PUT", path, json=json, **kw)

    # --- helpers ---------------------------------------------------------
    def run_job(self, name: str, force: bool = False):
        """Start a queue job. force=True reprocesses every asset, not only missing ones."""
        return self.put(f"/jobs/{name}", {"command": "start", "force": force})

    def queues(self) -> dict:
        return self.get("/jobs")

    def smart_search(self, query: str | None = None, query_asset_id: str | None = None, size: int = 20, **filters):
        body = {"size": size, **filters}
        if query:
            body["query"] = query
        if query_asset_id:
            body["queryAssetId"] = query_asset_id
        return self.post("/search/smart", body)["assets"]["items"]

    def metadata_search(self, size: int = 50, **filters):
        return self.post("/search/metadata", {"size": size, **filters})["assets"]["items"]
