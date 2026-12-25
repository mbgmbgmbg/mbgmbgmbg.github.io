#!/usr/bin/env python3
"""Rewrite cover/avatar proxy paths for the static GitHub Pages deployment.

GitHub Pages does not run the Cloudflare Pages Functions in functions/api/.
The original image function tries wsrv.nl first; this site is hosted on
GitHub Pages, so point the image URLs at an already-deployed Jasna-LTX image
proxy. Run this after data updates and before committing data/movies.json.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "movies.json"
IMAGE_PROXY = "https://jasna-ltx-62v.pages.dev"
PREFIX = "/api/img?"


def fix(value):
    if isinstance(value, str):
        return IMAGE_PROXY + value if value.startswith(PREFIX) else value
    if isinstance(value, list):
        return [fix(item) for item in value]
    if isinstance(value, dict):
        return {key: fix(item) for key, item in value.items()}
    return value


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    fixed = fix(data)
    if fixed != data:
        DATA.write_text(
            json.dumps(fixed, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )
        print("已将封面和头像地址改为 GitHub Pages 可用的图片代理地址")
    else:
        print("封面和头像地址已是 GitHub Pages 可用地址")


if __name__ == "__main__":
    main()
