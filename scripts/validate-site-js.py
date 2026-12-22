#!/usr/bin/env python3
from pathlib import Path
import re, subprocess, sys
html = Path("index.html").read_text(encoding="utf-8")
blocks = re.findall(r"<script\\b[^>]*>([\\s\\S]*?)</script\\s*>", html, re.I)
print("Inline script blocks:", len(blocks))
if not blocks:
    raise SystemExit("No inline scripts found")
failed = False
for i, code in enumerate(blocks, 1):
    p = Path(f"/tmp/wwe-inline-{i}.js")
    p.write_text(code, encoding="utf-8")
    r = subprocess.run(["node", "--check", str(p)], text=True, capture_output=True)
    if r.returncode:
        failed = True
        print(f"\nSCRIPT {i} SYNTAX ERROR:\n{r.stderr}")
    else:
        print(f"Script {i}: syntax OK ({len(code)} chars)")
if failed:
    raise SystemExit(1)
