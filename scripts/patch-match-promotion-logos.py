from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """        function showLogoHtml(showName, extraClass) {
            const rawText = (showName || '').trim();
            const src = SHOW_LOGOS[rawText.toLowerCase()];
            if (!src) return escapeHtml(rawText);
            return '<img loading="lazy" decoding="async" class="show-logo ' + (extraClass || '') + '" src="' + src + '" alt="' + escapeHtml(rawText) + '" title="' + escapeHtml(rawText) + '">';
        }"""
new = old + """

        // Логотип в карточке матча определяется промоушеном, а не названием шоу.
        function promotionLogoHtml(match, extraClass) {
            const promotionId = promotionIdForMatch(match);
            return showLogoHtml(promotionId, extraClass);
        }"""
if s.count(old) != 1: raise SystemExit("showLogoHtml definition not found uniquely")
s = s.replace(old, new)

replacements = [
    ("showLogoHtml(m.show_name)", "promotionLogoHtml(m)"),
    ("showLogoHtml(data.show_name)", "promotionLogoHtml(data)")
]
for old_call, new_call in replacements:
    n=s.count(old_call)
    expected=2 if old_call=="showLogoHtml(m.show_name)" else 1
    if n != expected: raise SystemExit(f"{old_call}: expected {expected}, found {n}")
    s=s.replace(old_call,new_call)

p.write_text(s, encoding="utf-8")
print("Match promotion logo patch applied.")
