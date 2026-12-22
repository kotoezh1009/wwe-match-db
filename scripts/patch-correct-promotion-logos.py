from pathlib import Path
import re

p = Path("index.html")
s = p.read_text(encoding="utf-8")
pattern = r"""        // У еженедельных шоу и PLE остаются собственные логотипы\.\n        // У остальных шоу показывается логотип промоушена\.\n        function promotionLogoHtml\(match, extraClass\) \{.*?\n        \}"""
replacement = """        // Для AAA, TNA и NJPW используем логотип промоушена.
        // Для WWE и AEW сохраняем логотип конкретного шоу или PLE.
        function promotionLogoHtml(match, extraClass) {
            const promotionId = promotionIdForMatch(match);
            if (['aaa', 'tna', 'njpw'].includes(String(promotionId || '').toLowerCase())) {
                return showLogoHtml(promotionId, extraClass);
            }
            return showLogoHtml(match && match.show_name, extraClass);
        }"""
s2, n = re.subn(pattern, lambda _: replacement, s, count=1, flags=re.S)
if n != 1:
    raise SystemExit(f"Expected one logo helper, replaced {n}")
p.write_text(s2, encoding="utf-8")
print("Updated: only AAA/TNA/NJPW use promotion logos; WWE/AEW use show or PLE logos.")
