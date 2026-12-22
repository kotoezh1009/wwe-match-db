from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
bad="'night of champions 2026': 6.35,\\n            'night of champions 2025': 5.45,"
good="'night of champions 2026': 6.35,\n            'night of champions 2025': 5.45,"
if bad not in s:
    raise SystemExit("Expected malformed Night of Champions rating entry was not found; no changes made.")
s=s.replace(bad,good,1)
p.write_text(s,encoding="utf-8")
print("Fixed malformed newline in SHOW_CAGEMATCH_RATINGS.")
