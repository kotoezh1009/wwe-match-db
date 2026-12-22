#!/usr/bin/env python3
"""Move embedded raster data-URI images out of index.html into cacheable files."""
from pathlib import Path
import base64
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"
ASSET_DIR = ROOT / "assets" / "wrestlers"
pattern = re.compile(
    r"data:image/(webp|png|jpe?g|gif);base64,([A-Za-z0-9+/=\r\n]+)",
    re.IGNORECASE,
)

source = HTML.read_text(encoding="utf-8")
created = {}
total_bytes = 0

def replace(match):
    global total_bytes
    mime = match.group(1).lower()
    encoded = re.sub(r"\s+", "", match.group(2))
    try:
        binary = base64.b64decode(encoded, validate=True)
    except Exception as exc:
        raise SystemExit(f"Invalid embedded image data: {exc}")
    if not binary:
        raise SystemExit("Found an empty embedded image; stopping without changing index.html.")
    digest = hashlib.sha256(binary).hexdigest()[:20]
    ext = "jpg" if mime in ("jpg", "jpeg") else mime
    rel = f"assets/wrestlers/{digest}.{ext}"
    target = ROOT / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        target.write_bytes(binary)
    created[rel] = len(binary)
    total_bytes += len(binary)
    return rel

updated, count = pattern.subn(replace, source)
if count == 0:
    print("No embedded raster images found; nothing to do.")
    raise SystemExit(0)

HTML.write_text(updated, encoding="utf-8")
print(f"Extracted {count} embedded images ({len(created)} unique files, {total_bytes:,} bytes).")
print(f"index.html: {len(source.encode('utf-8')):,} -> {len(updated.encode('utf-8')):,} bytes.")
