from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
start=s.index("        function promotionIdForMatch(match) {")
end=s.index("\n        function promoShowStats", start)
new="""        function promotionIdForMatch(match) {
            const storedPromo = String(match && match.promotion_id || '').trim().toLowerCase();
            if (storedPromo && PROMOTIONS.some(function (p) { return p.id === storedPromo; })) {
                return storedPromo;
            }
            const name = String(match && match.show_name || '').trim();
            const legacy = PROMOTIONS.find(function (p) { return p.id !== 'wwe' && promoOwnsShow(p, name); });
            if (legacy) return legacy.id;
            if (match && promoOwnsShow(PROMOTIONS.find(function (p) { return p.id === 'wwe'; }), name, match)) return 'wwe';
            return null;
        }

        function promoOwnsShow(promo, showName, match) {
            if (!promo || !showName) return false;
            const normalizedShow = String(showName).trim().toLowerCase();
            const isWeekly = (promo.weekly || []).some(function (name) {
                return String(name).trim().toLowerCase() === normalizedShow;
            });
            // Узнаваемые WWE-шоу должны оставаться в каталоге WWE даже если
            // в старой строке БД ошибочно сохранён другой promotion_id.
            if (promo.id === 'wwe' && (isWeekly || isWwePleShow(showName) || isNxtPleFamily(pleFamilyName(showName)))) return true;
            if (isWeekly) return true;
            const storedPromo = String(match && match.promotion_id || '').trim().toLowerCase();
            if (storedPromo && PROMOTIONS.some(function (p) { return p.id === storedPromo; })) {
                return storedPromo === String(promo.id).toLowerCase();
            }
            if (promo.id === 'aew') return isAewPleShow(showName);
            if (promo.id === 'aaa') return isAaaPleShow(showName);
            if (promo.id === 'tna') return isTnaPleShow(showName);
            if (promo.id === 'njpw') return isNjpWPleShow(showName);
            if (promo.id === 'wwe') return false;
            return false;
        }
"""
s=s[:start]+new+s[end:]
p.write_text(s,encoding="utf-8")
print("Updated WWE ownership precedence and normalized promotion IDs.")
