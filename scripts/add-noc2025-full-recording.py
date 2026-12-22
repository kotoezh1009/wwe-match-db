from pathlib import Path
import re

p = Path("index.html")
s = p.read_text(encoding="utf-8")

show = "Night of Champions 2025"
video = "https://vkvideo.ru/video-222239091_456243559"

# Add the 2025 edition to both lists that activate the full-show interface.
anchor = "'Elimination Chamber 2025']"
count = s.count(anchor)
assert count == 2, f"Expected exactly 2 show-list anchors, found {count}"
s = s.replace(anchor, "'Elimination Chamber 2025', 'Night of Champions 2025']", 2)

# Register the full-show recording. The UI will render it in the existing player.
map_start = "const SHOW_FULL_RECORDINGS = {"
assert s.count(map_start) == 1, "SHOW_FULL_RECORDINGS declaration not unique"
assert "'Night of Champions 2025':" not in s, "2025 full-show entry already exists"
s = s.replace(map_start, map_start + " 'Night of Champions 2025': '" + video + "',", 1)

# Ensure the full-show URL is not accidentally mistaken for a match timestamp.
assert s.count(video) == 1
assert s.count("'Night of Champions 2025'") >= 3

p.write_text(s, encoding="utf-8")
print("Patched Night of Champions 2025 full-show player and both list-mode arrays.")
