"""Apply PIXORA's machine-learning settings to the PIXORA server.

- Smart search (Context): SigLIP 2 SO400M/16 @384 (multilingual, much stronger than ViT-B/32);
  text results above cosine distance 0.95 are hidden (measured: relevant <= ~0.94, unrelated >= ~0.95)
- OCR: PP-OCRv5_server (reads stylised text that the mobile model misses)
- Faces: buffalo_l; duplicates: on, maxDistance 0.015; online version check: off
"""
import json

from pixora_client import Pixora

CLIP_MODEL = "ViT-SO400M-16-SigLIP2-384__webli"
OCR_MODEL = "PP-OCRv5_server"

px = Pixora()
cfg = px.get("/system-config")
ml = cfg["machineLearning"]
before = {k: ml[k] for k in ("clip", "ocr", "facialRecognition", "duplicateDetection")}

ml["enabled"] = True
ml["clip"].update(enabled=True, modelName=CLIP_MODEL, maxDistance=0.95)
ml["ocr"].update(enabled=True, modelName=OCR_MODEL)
ml["facialRecognition"].update(enabled=True, modelName="buffalo_l")
# SigLIP 2 distances measured on the test set: true copies 0.004-0.013, burst shots 0.017
ml["duplicateDetection"].update(enabled=True, maxDistance=0.015)
cfg["newVersionCheck"]["enabled"] = False

after = px.put("/system-config", cfg)["machineLearning"]
print("before:", json.dumps(before))
print("after: ", json.dumps({k: after[k] for k in ("clip", "ocr", "facialRecognition", "duplicateDetection")}))
