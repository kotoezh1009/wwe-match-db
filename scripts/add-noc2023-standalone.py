from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
ASSET = ROOT / "assets/wrestlers/night-of-champions-2023.png"
LOGO_URL = "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/377bb3e8-ff8c-4984-8530-64b9afb9d321/dfur1c4-eb2f5779-9106-4a33-89d2-963146045bf9.png/v1/fill/w_1280%2Ch_990/wwe_night_of_champions_2023_logo_official_png_by_rahultr_dfur1c4-fullview.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9OTkwIiwicGF0aCI6IlwvZlwvMzc3YmIzZTgtZmY4Yy00OTg0LTg1MzAtNjRiOWFmYjlkMzIxXC9kZnVyMWM0LWViMmY1Nzc5LTkxMDYtNGEzMy04OWQyLTk2MzE0NjA0NWJmOS5wbmciLCJ3aWR0aCI6Ijw9MTI4MCJ9XV19.signature"
req = Request(LOGO_URL, headers={"User-Agent":"Mozilla/5.0"})
with urlopen(req, timeout=30) as response:
    data = response.read()
    ctype = response.headers.get("Content-Type", "")
if len(data) < 5000 or "image" not in ctype:
    raise RuntimeError(f"Logo download failed: {ctype}, {len(data)} bytes")
ASSET.parent.mkdir(parents=True, exist_ok=True)
ASSET.write_bytes(data)

s = INDEX.read_text(encoding="utf-8")
def once(old, new, label):
    global s
    if new in s: return
    if old not in s: raise RuntimeError(f"Cannot locate patch point: {label}")
    s = s.replace(old, new, 1)

# Local logo, Cagematch average (7.36 / 328 votes), official event page and recap.
once("'night of champions 2025': 'assets/wrestlers/night-of-champions-2025.jpg',",
     "'night of champions 2025': 'assets/wrestlers/night-of-champions-2025.jpg', 'night of champions 2023': 'assets/wrestlers/night-of-champions-2023.png',",
     "logo map")
once("'night of champions 2025': 5.45,",
     "'night of champions 2025': 5.45, 'night of champions 2023': 7.36,",
     "Cagematch rating map")

# Ensure the PLE family and edition exist even though no match records are being created.
needle = "            Object.keys(ownedShows).forEach(function (name) {\n                const fam = pleFamilyName(name);"
insert = """            if (promo.id === 'wwe' && (!year || year === '2023')) {
                ownedShows['Night of Champions 2023'] = { name: 'Night of Champions 2023', count: 0, lastDate: '2023-05-27' };
            }
            Object.keys(ownedShows).forEach(function (name) {
                const fam = pleFamilyName(name);"""
once(needle, insert, "virtual PLE family")
needle = "                const editions = Object.keys(editionDates).sort(function (a, b) {"
insert = """                if (famKey === pleFamilyKey('Night of Champions') && (!famYear || famYear === '2023')) {
                    editionDates['Night of Champions 2023'] = { first: '2023-05-27', last: '2023-05-27', count: 0 };
                }
                const editions = Object.keys(editionDates).sort(function (a, b) {"""
once(needle, insert, "virtual edition")

# Make the no-match edition selectable in the global show filter.
needle = "            ).sort((a, b) => a.localeCompare(b, 'ru'));"
insert = """            );
            if (!shows.includes('Night of Champions 2023')) shows.push('Night of Champions 2023');
            shows.sort((a, b) => a.localeCompare(b, 'ru'));"""
once(needle, insert, "show filter")

# Treat this as a special event page so the empty match list can still show the official video recap.
needle = "'Money In The Bank 2026', 'Royal Rumble 2020'"
insert = "'Money In The Bank 2026', 'Night of Champions 2023', 'Royal Rumble 2020'"
once(needle, insert, "special show mode")

needle = "                videosWrap.innerHTML = specialShow === 'Elimination Chamber 2022' ? '' : list.map(function (g) {"
insert = """                if (specialShow === 'Night of Champions 2023' && !list.length) {
                    const recap = 'https://www.youtube.com/watch?v=OvI2mYYt750';
                    videosWrap.innerHTML = '<div class="wm42-show-video"><div class="wm42-show-video-head"><span class="wm42-show-video-title">Официальные хайлайты WWE — Night of Champions 2023</span><a class="wm42-show-video-link" href="https://www.wwe.com/shows/nightofchampions/2023" target="_blank" rel="noopener noreferrer">Страница шоу WWE ↗</a></div>' + buildRecordingEmbed(recap) + '</div>';
                } else {
                    videosWrap.innerHTML = specialShow === 'Elimination Chamber 2022' ? '' : list.map(function (g) {"""
once(needle, insert, "official video recap")
needle = "                }).join('');\n                videosWrap.classList.toggle('hidden', videosWrap.innerHTML.trim() === '');"
insert = """                    }).join('');
                }
                videosWrap.classList.toggle('hidden', videosWrap.innerHTML.trim() === '');"""
once(needle, insert, "close video list")

INDEX.write_text(s, encoding="utf-8")
print(f"Downloaded logo: {len(data)} bytes; updated index.html")
