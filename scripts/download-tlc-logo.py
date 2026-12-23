from pathlib import Path
import urllib.request
url="https://www.wwe.com/f/styles/og_image/public/2018/12/vmssg_f93yf--4f28d1d26958edd8f84d53b8aa2ddb1d.jpg"
out=Path("assets/wrestlers/wwe-tlc-logo.png")
out.parent.mkdir(parents=True,exist_ok=True)
data=urllib.request.urlopen(url,timeout=30).read()
if len(data)<5000: raise SystemExit("Logo download too small")
# Preserve original format; the CDN returns JPEG.
out=out.with_suffix(".jpg")
out.write_bytes(data)
print(f"Saved {out} ({len(data)} bytes)")
