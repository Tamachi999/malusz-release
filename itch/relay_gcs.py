#!/usr/bin/env python3
"""Sube un archivo a la URL firmada de GCS que genera itch.io (se ejecuta en GitHub Actions)."""
import json
import os
import sys

import requests


def main():
    url = os.environ["UPLOAD_URL"]
    params = json.loads(os.environ["POST_PARAMS"])
    path = os.environ["FILE_PATH"]
    name = os.path.basename(path)
    ctype = "image/jpeg" if name.lower().endswith((".jpg", ".jpeg")) else "application/octet-stream"
    with open(path, "rb") as fh:
        r = requests.post(url, data=params, files={"file": (name, fh, ctype)}, timeout=180)
    print("status:", r.status_code)
    print(r.text[:800])
    r.raise_for_status()


if __name__ == "__main__":
    main()
