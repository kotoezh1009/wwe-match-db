from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
ASSET = ROOT / "assets" / "wrestlers" / "night-of-champions-2025.jpg"
INDEX = ROOT / "index.html"

sources = [
    "https://wrestlebr.com/wp-content/uploads/2025/05/night-of-champions-25.jpg",
    "https://www.wwe.com/f/styles/wwe_large/public/all/2025/05/Night_of_Champions_Riyadh--07290455afa938461a936b0defb1878f.png",
]
data = None
last_error = None
for url in sources:
    try:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; WMDAssetBot/1.0)", "Referer": "https://www.google.com/"})
        with urlopen(req, timeout=30) as response:
            candidate = response.read()
            content_type = response.headers.get("Content-Type", "")
        if len(candidate) < 5000 or not content_type.startswith("image/"):
            raise RuntimeError(f"Недопустимый ответ: {content_type}, {len(candidate)} bytes")
        data = candidate
        break
    except Exception as exc:
        last_error = exc

if data is None:
    raise RuntimeError(f"Не удалось получить файл логотипа ни из одного источника: {last_error}")

ASSET.parent.mkdir(parents=True, exist_ok=True)
ASSET.write_bytes(data)

s = INDEX.read_text(encoding="utf-8")
old = "'night of champions 2025': 'https://www.wwe.com/f/styles/wwe_large/public/all/2025/05/Night_of_Champions_Riyadh--07290455afa938461a936b0defb1878f.png',"
new = "'night of champions 2025': 'assets/wrestlers/night-of-champions-2025.jpg',"
if old not in s:
    if new not in s:
        raise RuntimeError("Не найдено ожидаемое правило логотипа Night of Champions 2025")
else:
    s = s.replace(old, new, 1)
INDEX.write_text(s, encoding="utf-8")
print(f"Логотип сохранён локально: {ASSET.relative_to(ROOT)} ({len(data)} bytes)")
