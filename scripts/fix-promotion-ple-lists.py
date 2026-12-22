from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """        function pleFamiliesFor(promo, statsMap) {
            const byFam = {};
            Object.keys(statsMap || {}).forEach(function (name) {
                if ((promo.weekly || []).indexOf(name) !== -1) return;
                const fam = pleFamilyName(name);
                if (!byFam[fam]) byFam[fam] = { family: fam, count: 0, lastDate: '', editions: 0 };
                byFam[fam].count += Number(statsMap[name].count) || 0;
                const ld = String(statsMap[name].lastDate || '');
                if (ld > byFam[fam].lastDate) byFam[fam].lastDate = ld;
                byFam[fam].editions += 1;
            });
            return Object.keys(byFam).map(function (k) { return byFam[k]; }).sort(function (a, b) {
                return String(b.lastDate).localeCompare(String(a.lastDate));
            });
        }
"""
new = """        function pleFamiliesFor(promo, statsMap, year) {
            const byFam = {};
            const ownedShows = {};
            (allMatches || []).forEach(function (match) {
                const name = String(match.show_name || '').trim();
                if (!name || (promo.weekly || []).indexOf(name) !== -1) return;
                if (year && String(match.match_date || '').slice(0, 4) !== String(year)) return;
                // В PLE конкретного промоушена попадают только его собственные матчи.
                if (!promoOwnsShow(promo, name, match)) return;
                if (!statsMap || !statsMap[name]) return;
                if (!ownedShows[name]) ownedShows[name] = { name: name, count: 0, lastDate: '' };
                ownedShows[name].count += 1;
                const d = String(match.match_date || '');
                if (d > ownedShows[name].lastDate) ownedShows[name].lastDate = d;
            });
            Object.keys(ownedShows).forEach(function (name) {
                const fam = pleFamilyName(name);
                if (!byFam[fam]) byFam[fam] = { family: fam, count: 0, lastDate: '', editions: 0 };
                byFam[fam].count += ownedShows[name].count;
                const ld = ownedShows[name].lastDate;
                if (ld > byFam[fam].lastDate) byFam[fam].lastDate = ld;
                byFam[fam].editions += 1;
            });
            return Object.keys(byFam).map(function (k) { return byFam[k]; }).sort(function (a, b) {
                return String(b.lastDate).localeCompare(String(a.lastDate));
            });
        }
"""
if old not in s:
    raise SystemExit("Не найден блок pleFamiliesFor; index.html не изменён.")
s = s.replace(old, new, 1)

old_call = "            const pleFamilies = pleFamiliesFor(promo, pleStats);"
new_call = "            const pleFamilies = pleFamiliesFor(promo, pleStats, pleYear);"
if old_call not in s:
    raise SystemExit("Не найден вызов pleFamiliesFor; index.html не изменён.")
s = s.replace(old_call, new_call, 1)

needle = """            const familyParam = String(urlParams.get('family') || '').trim();
"""
insert = """            // Для TNA и NJPW нет отдельного каталога PLE: открываем общий список матчей.
            if (promo.id === 'tna' || promo.id === 'njpw') {
                window.location.replace('index.html?view=list&promo=' + encodeURIComponent(promo.id));
                return;
            }

            const familyParam = String(urlParams.get('family') || '').trim();
"""
if needle not in s:
    raise SystemExit("Не найдено место для перенаправления TNA/NJPW; index.html не изменён.")
s = s.replace(needle, insert, 1)

p.write_text(s, encoding="utf-8")
print("PLE разделены по промоушенам; для TNA/NJPW включён общий список матчей.")
