from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """        // Логотип в карточке матча определяется промоушеном, а не названием шоу.
        function promotionLogoHtml(match, extraClass) {
            const promotionId = promotionIdForMatch(match);
            return showLogoHtml(promotionId, extraClass);
        }"""
new = """        // У еженедельных шоу и PLE остаются собственные логотипы.
        // У остальных шоу показывается логотип промоушена.
        function promotionLogoHtml(match, extraClass) {
            const showName = String(match && match.show_name || '').trim();
            const normalizedShow = showName.toLowerCase();
            const weeklyShows = [
                'raw', 'monday night raw',
                'smackdown', 'friday night smackdown',
                'dynamite', 'collision'
            ];
            const hasWeeklyLogo = weeklyShows.includes(normalizedShow);
            const hasPleLogo = !!SHOW_LOGOS[normalizedShow] && normalizedShow !== 'john cena classic';
            if (hasWeeklyLogo || hasPleLogo) {
                return showLogoHtml(showName, extraClass);
            }
            return showLogoHtml(promotionIdForMatch(match), extraClass);
        }"""
if s.count(old) != 1:
    raise SystemExit(f"promotionLogoHtml definition expected once, found {s.count(old)}")
s = s.replace(old, new)
p.write_text(s, encoding="utf-8")
print("Updated match logo rules.")
