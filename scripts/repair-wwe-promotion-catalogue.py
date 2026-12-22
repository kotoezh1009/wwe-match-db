from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """        function promoOwnsShow(promo, showName, match) {
            if (!promo || !showName) return false;
            if (match && match.promotion_id) return String(match.promotion_id) === String(promo.id);
            if ((promo.weekly || []).indexOf(showName) !== -1) return true;
            if (promo.id === 'aew') return isAewPleShow(showName);
            if (promo.id === 'aaa') return isAaaPleShow(showName);
            if (promo.id === 'tna') return isTnaPleShow(showName);
            if (promo.id === 'njpw') return isNjpWPleShow(showName);
            if (promo.id === 'wwe') return isWwePleShow(showName) || isNxtPleFamily(pleFamilyName(showName));
            return false;
        }"""
new = """        function promoOwnsShow(promo, showName, match) {
            if (!promo || !showName) return false;
            // Старые строки могут содержать promotion_id в другом регистре
            // или устаревшее значение. Сравниваем нормализованно, а неизвестное
            // значение классифицируем по названию шоу, чтобы WWE не пропадал из каталога.
            const storedPromo = String(match && match.promotion_id || '').trim().toLowerCase();
            if (storedPromo && PROMOTIONS.some(function (p) { return p.id === storedPromo; })) {
                return storedPromo === String(promo.id).toLowerCase();
            }
            const normalizedShow = String(showName).trim().toLowerCase();
            if ((promo.weekly || []).some(function (name) { return String(name).trim().toLowerCase() === normalizedShow; })) return true;
            if (promo.id === 'aew') return isAewPleShow(showName);
            if (promo.id === 'aaa') return isAaaPleShow(showName);
            if (promo.id === 'tna') return isTnaPleShow(showName);
            if (promo.id === 'njpw') return isNjpWPleShow(showName);
            if (promo.id === 'wwe') return isWwePleShow(showName) || isNxtPleFamily(pleFamilyName(showName));
            return false;
        }"""
if old not in s:
    raise SystemExit("promoOwnsShow function did not match expected source")
s = s.replace(old, new, 1)
old_regex = "return pleFamilyName(showName).normalize('NFKC').toLocaleLowerCase().replace(/\\\\s+/g, ' ').trim();"
new_regex = "return pleFamilyName(showName).normalize('NFKC').toLocaleLowerCase().replace(/\\s+/g, ' ').trim();"
if old_regex in s:
    s = s.replace(old_regex, new_regex, 1)
p.write_text(s, encoding="utf-8")
print("Normalized promotion matching and restored fallback classification for legacy WWE rows.")

# Trigger a fresh run after workflow registration.

# Re-run after workflow concurrency fix.
