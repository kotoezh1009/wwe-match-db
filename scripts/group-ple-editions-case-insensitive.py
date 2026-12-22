from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
needle="""        function pleFamiliesFor(promo, statsMap, year) {
            const byFam = {};"""
replacement="""        // Сравниваем названия семейств PLE без учёта регистра:
        // например, Night Of Champions 2025 и Night of Champions 2026
        // должны открывать одну общую карточку серии.
        function pleFamilyKey(showName) {
            return pleFamilyName(showName).normalize('NFKC').toLocaleLowerCase().replace(/\\\\s+/g, ' ').trim();
        }

        function pleFamiliesFor(promo, statsMap, year) {
            const byFam = {};"""
if needle not in s: raise SystemExit("pleFamiliesFor anchor missing")
s=s.replace(needle,replacement,1)
s=s.replace("""            (allMatches || []).forEach(function (match) {
                const name = String(match.show_name || '').trim();
                if (!name || (promo.weekly || []).indexOf(name) !== -1) return;
                if (year && String(match.match_date || '').slice(0, 4) !== String(year)) return;
                // В PLE конкретного промоушена попадают только его собственные матчи.""","""            // Сначала обрабатываем новые выпуски: название карточки серии
            // сохраняет написание самого свежего уже существующего выпуска.
            (allMatches || []).slice().sort(function (a, b) {
                return String(b.match_date || '').localeCompare(String(a.match_date || ''));
            }).forEach(function (match) {
                const name = String(match.show_name || '').trim();
                if (!name || (promo.weekly || []).indexOf(name) !== -1) return;
                if (year && String(match.match_date || '').slice(0, 4) !== String(year)) return;
                // В PLE конкретного промоушена попадают только его собственные матчи.""",1)
s=s.replace("""                const fam = pleFamilyName(name);
                if (!byFam[fam]) byFam[fam] = { family: fam, count: 0, lastDate: '', editions: 0 };
                byFam[fam].count += ownedShows[name].count;
                const ld = ownedShows[name].lastDate;
                if (ld > byFam[fam].lastDate) byFam[fam].lastDate = ld;
                byFam[fam].editions += 1;""","""                const fam = pleFamilyName(name);
                const famKey = pleFamilyKey(name);
                if (!byFam[famKey]) byFam[famKey] = { family: fam, count: 0, lastDate: '', editions: 0 };
                byFam[famKey].count += ownedShows[name].count;
                const ld = ownedShows[name].lastDate;
                if (ld > byFam[famKey].lastDate) byFam[famKey].lastDate = ld;
                byFam[famKey].editions += 1;""",1)
s=s.replace("""                const famKey = pleFamilyName(familyParam);
                const famYearRaw""","""                const famKey = pleFamilyKey(familyParam);
                const famYearRaw""",1)
s=s.replace("""                    if (pleFamilyName(name) !== famKey) return;""","""                    if (pleFamilyKey(name) !== famKey) return;""",1)
p.write_text(s,encoding="utf-8")
print("Updated PLE family grouping and edition matching to ignore case differences.")
