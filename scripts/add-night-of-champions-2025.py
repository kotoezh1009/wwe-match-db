from pathlib import Path
import json

path = Path("index.html")
html = path.read_text(encoding="utf-8")
marker = "const EMBEDDED_MATCHES = "
start = html.find(marker)
if start < 0:
    raise SystemExit("EMBEDDED_MATCHES declaration not found")
array_start = start + len(marker)
existing, consumed = json.JSONDecoder().raw_decode(html[array_start:])
array_end = array_start + consumed

new_matches = [
    {
        "id": "embedded-noc2025-cody-orton",
        "match_date": "2025-06-28",
        "show_name": "Night of Champions 2025",
        "participants": "Cody Rhodes vs Randy Orton",
        "match_type": "King Of The Ring 2025 Final Match",
        "championship": None,
        "rating_cagematch": 7.32,
        "rating_wmd": None,
        "recording_url": None,
        "source_url": "https://www.wwe.com/article/full-wwe-night-of-champions-2025-results",
        "notes": "Финал турнира King of the Ring 2025."
    },
    {
        "id": "embedded-noc2025-rhea-raquel",
        "match_date": "2025-06-28",
        "show_name": "Night of Champions 2025",
        "participants": "Rhea Ripley vs Raquel Rodriguez",
        "match_type": "Riyadh Boulevard Street Fight",
        "championship": None,
        "rating_cagematch": 7.14,
        "rating_wmd": None,
        "recording_url": None,
        "source_url": "https://www.wwe.com/article/full-wwe-night-of-champions-2025-results",
        "notes": "Riyadh Boulevard Street Fight."
    },
    {
        "id": "embedded-noc2025-sami-kross",
        "match_date": "2025-06-28",
        "show_name": "Night of Champions 2025",
        "participants": "Sami Zayn vs Karrion Kross",
        "match_type": "Singles Match",
        "championship": None,
        "rating_cagematch": 5.26,
        "rating_wmd": None,
        "recording_url": None,
        "source_url": "https://www.wwe.com/article/full-wwe-night-of-champions-2025-results",
        "notes": None
    },
    {
        "id": "embedded-noc2025-solo-jacob",
        "match_date": "2025-06-28",
        "show_name": "Night of Champions 2025",
        "participants": "Solo Sikoa vs Jacob Fatu",
        "match_type": "WWE United States Title Match",
        "championship": "WWE United States Championship",
        "rating_cagematch": 5.44,
        "rating_wmd": None,
        "recording_url": None,
        "source_url": "https://www.wwe.com/article/full-wwe-night-of-champions-2025-results",
        "notes": "Solo Sikoa победил Jacob Fatu и завоевал титул."
    },
    {
        "id": "embedded-noc2025-jade-asuka",
        "match_date": "2025-06-28",
        "show_name": "Night of Champions 2025",
        "participants": "Jade Cargill vs Asuka",
        "match_type": "Queen Of The Ring 2025 Final Match",
        "championship": None,
        "rating_cagematch": 4.09,
        "rating_wmd": None,
        "recording_url": None,
        "source_url": "https://www.wwe.com/article/full-wwe-night-of-champions-2025-results",
        "notes": "Финал турнира Queen of the Ring 2025."
    },
    {
        "id": "embedded-noc2025-cena-punk",
        "match_date": "2025-06-28",
        "show_name": "Night of Champions 2025",
        "participants": "John Cena vs CM Punk",
        "match_type": "Undisputed WWE Title Match",
        "championship": "Undisputed WWE Championship",
        "rating_cagematch": 6.23,
        "rating_wmd": None,
        "recording_url": None,
        "source_url": "https://www.wwe.com/article/full-wwe-night-of-champions-2025-results",
        "notes": None
    }
]

ids = {str(m.get("id")) for m in existing}
keys = {
    (
        m.get("match_date"), str(m.get("show_name", "")).lower().strip(),
        str(m.get("participants", "")).lower().strip(),
        str(m.get("match_type", "")).lower().strip()
    )
    for m in existing
}
added = 0
for m in new_matches:
    key = (
        m["match_date"], m["show_name"].lower(), m["participants"].lower(),
        m["match_type"].lower()
    )
    if m["id"] in ids or key in keys:
        continue
    existing.append(m)
    ids.add(m["id"])
    keys.add(key)
    added += 1

if not added:
    print("All six Night of Champions 2025 matches are already embedded.")
    raise SystemExit(0)

replacement = json.dumps(existing, ensure_ascii=False, separators=(",", ":"))
html = html[:array_start] + replacement + html[array_end:]
path.write_text(html, encoding="utf-8")
print(f"Added {added} Night of Champions 2025 matches to the site's built-in fallback catalogue.")
