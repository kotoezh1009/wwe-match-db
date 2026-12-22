from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")
if 'id="f_promotion_id"' in s:
    print("Promotion selector already installed; no changes needed.")
    raise SystemExit(0)

def rep(old, new, label, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f"{label}: expected {count} occurrence(s), found {n}")
    s = s.replace(old, new)

rep('''                        <div class="form-group">
                            <label class="form-label" for="f_show_name">Шоу *</label>''',
'''                        <div class="form-group">
                            <label class="form-label" for="f_promotion_id">Промоушен *</label>
                            <select id="f_promotion_id" class="input" required>
                                <option value="wwe">WWE</option>
                                <option value="aew">AEW</option>
                                <option value="aaa">AAA</option>
                                <option value="tna">TNA</option>
                                <option value="njpw">NJPW</option>
                            </select>
                        </div>

                        <div class="form-group">
                            <label class="form-label" for="f_show_name">Шоу *</label>''', "add promotion selector")

rep('''        function promoOwnsShow(promo, showName) {
            if (!promo || !showName) return false;
            if ((promo.weekly || []).indexOf(showName) !== -1) return true;''',
'''        function promoOwnsShow(promo, showName, match) {
            if (!promo || !showName) return false;
            if (match && match.promotion_id) return String(match.promotion_id) === String(promo.id);
            if ((promo.weekly || []).indexOf(showName) !== -1) return true;''', "promotion-aware matching")

rep('''        function promoShowStats(promo, stats) {
            const owned = {};
            Object.keys(stats || {}).forEach(function (name) {
                if (promoOwnsShow(promo, name)) owned[name] = stats[name];
            });
            return owned;
        }''',
'''        function promoShowStats(promo, stats) {
            const owned = {};
            (allMatches || []).forEach(function (m) {
                const name = String(m.show_name || '').trim();
                if (!name || !stats || !stats[name] || !promoOwnsShow(promo, name, m)) return;
                if (!owned[name]) owned[name] = { name: name, count: 0, lastDate: '' };
                owned[name].count += 1;
                const d = String(m.match_date || '');
                if (d > owned[name].lastDate) owned[name].lastDate = d;
            });
            return owned;
        }''', "promotion-specific show statistics")

rep('''                if (!promoOwnsShow(promo, name) || (promo.weekly || []).indexOf(name) !== -1) return;''',
'''                if ((promo.weekly || []).indexOf(name) !== -1) return;''', "PLE family stats already filtered")

rep('''                    if (!name || !promoOwnsShow(promo, name) || (promo.weekly || []).indexOf(name) !== -1) return;''',
'''                    if (!name || !promoOwnsShow(promo, name, m) || (promo.weekly || []).indexOf(name) !== -1) return;''', "PLE edition ownership")

rep("if (promoParam && !wm42Mode && !promoOwnsShow(promoParam, m.show_name)) return false;",
    "if (promoParam && !wm42Mode && !promoOwnsShow(promoParam, m.show_name, m)) return false;", "match list filter")

rep("document.getElementById('f_show_name').value = (match ? match.show_name : '') || '';",
'''document.getElementById('f_show_name').value = (match ? match.show_name : '') || '';
            document.getElementById('f_promotion_id').value = promotionIdForMatch(match);''', "modal promotion value")

rep("show_name: document.getElementById('f_show_name').value.trim(),",
'''show_name: document.getElementById('f_show_name').value.trim(),
                    promotion_id: document.getElementById('f_promotion_id').value,''', "save promotion")

rep("show_name: String(item.show_name).trim(),",
'''show_name: String(item.show_name).trim(),
                        promotion_id: (item.promotion_id && PROMOTIONS.some(function (p) { return p.id === String(item.promotion_id); })) ? String(item.promotion_id) : null,''', "import promotion")

anchor = '''        function promoOwnsShow(promo, showName, match) {'''
helper = '''        function promotionIdForMatch(match) {
            if (match && match.promotion_id && PROMOTIONS.some(function (p) { return p.id === String(match.promotion_id); })) {
                return String(match.promotion_id);
            }
            const name = String(match && match.show_name || '').trim();
            const legacy = PROMOTIONS.find(function (p) { return p.id !== 'wwe' && promoOwnsShow(p, name); });
            return legacy ? legacy.id : 'wwe';
        }

'''
rep(anchor, helper + anchor, "legacy promotion inference")

p.write_text(s, encoding="utf-8")
print("Promotion selector patch applied.")
