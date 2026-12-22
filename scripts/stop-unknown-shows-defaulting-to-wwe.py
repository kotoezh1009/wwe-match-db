from pathlib import Path
p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """            const name = String(match && match.show_name || '').trim();
            const legacy = PROMOTIONS.find(function (p) { return p.id !== 'wwe' && promoOwnsShow(p, name); });
            return legacy ? legacy.id : 'wwe';
"""
new = """            const name = String(match && match.show_name || '').trim();
            const legacy = PROMOTIONS.find(function (p) { return p.id !== 'wwe' && promoOwnsShow(p, name); });
            if (legacy) return legacy.id;
            if (match && promoOwnsShow(PROMOTIONS.find(function (p) { return p.id === 'wwe'; }), name)) return 'wwe';
            // Неизвестное шоу нельзя автоматически приписывать WWE.
            return null;
"""
if old not in s: raise SystemExit("Не найден fallback promotionIdForMatch")
s = s.replace(old, new, 1)

old2 = """            if (promo.id === 'wwe') return ALL_PROMO_WEEKLY.indexOf(showName) === -1 && !isAewPleShow(showName) && !isAaaPleShow(showName) && !isTnaPleShow(showName) && !isNjpWPleShow(showName);
"""
new2 = """            if (promo.id === 'wwe') return isWwePleShow(showName) || isNxtPleFamily(pleFamilyName(showName));
"""
if old2 not in s: raise SystemExit("Не найдено правило WWE в promoOwnsShow")
s = s.replace(old2, new2, 1)

p.write_text(s, encoding="utf-8")
print("Unknown show names are no longer assigned to WWE by default.")
