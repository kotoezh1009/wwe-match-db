from pathlib import Path
p = Path("index.html")
s = p.read_text(encoding="utf-8")
anchor = "            'night of champions 2026': 'assets/wrestlers/750e9544360405588ac0.webp',"
assert s.count(anchor) == 1, "Не найдено уникальное место для логотипа Night of Champions"
entry = anchor + "\n            'night of champions 2025': 'https://www.wwe.com/f/styles/wwe_large/public/all/2025/05/Night_of_Champions_Riyadh--07290455afa938461a936b0defb1878f.png',"
s = s.replace(anchor, entry, 1)
p.write_text(s, encoding="utf-8")
print("Добавлен официальный логотип Night of Champions 2025")
