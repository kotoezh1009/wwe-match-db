from pathlib import Path
p = Path("index.html")
s = p.read_text(encoding="utf-8")
anchor = """        function pleFamilyKey(showName) {
            return pleFamilyName(showName).normalize('NFKC').toLocaleLowerCase().replace(/\\s+/g, ' ').trim();
        }
"""
insert = anchor + """
        // Каноническое написание названий серий PLE в интерфейсе.
        function pleFamilyDisplay(showName) {
            const key = pleFamilyKey(showName);
            const official = {
                'night of champions': 'Night of Champions',
                'money in the bank': 'Money in the Bank',
                'royal rumble': 'Royal Rumble',
                'wrestlemania': 'WrestleMania',
                'elimination chamber': 'Elimination Chamber',
                'survivor series': 'Survivor Series',
                'clash at the castle': 'Clash at the Castle',
                'crown jewel': 'Crown Jewel',
                'king of the ring': 'King of the Ring',
                'queen of the ring': 'Queen of the Ring',
                'backlash': 'Backlash',
                'bad blood': 'Bad Blood',
                'judgment day': 'Judgment Day',
                'great american bash': 'The Great American Bash',
                'great balls of fire': 'Great Balls of Fire',
                'payback': 'Payback',
                'fastlane': 'Fastlane',
                'extreme rules': 'Extreme Rules',
                'hell in a cell': 'Hell in a Cell',
                'tables ladders chairs': 'TLC: Tables, Ladders & Chairs'
            };
            if (official[key]) return official[key];
            return pleFamilyName(showName).replace(/\\b[a-z]/g, function (c) { return c.toUpperCase(); });
        }
"""
assert s.count(anchor) == 1
s = s.replace(anchor, insert, 1)
s = s.replace("if (!byFam[famKey]) byFam[famKey] = { family: fam, count: 0, lastDate: '', editions: 0 };",
              "if (!byFam[famKey]) byFam[famKey] = { family: pleFamilyDisplay(fam), count: 0, lastDate: '', editions: 0 };",1)
s = s.replace("'<div class=\"home-section-head\"><h3>' + escapeHtml(famKey) + '</h3>' +",
              "'<div class=\"home-section-head\"><h3>' + escapeHtml(pleFamilyDisplay(familyParam)) + '</h3>' +",1)
s = s.replace("'Все выпуски \\u00AB' + escapeHtml(famKey) + '\\u00BB (' + escapeHtml(promo.name) + ').</p>'",
              "'Все выпуски \\u00AB' + escapeHtml(pleFamilyDisplay(familyParam)) + '\\u00BB (' + escapeHtml(promo.name) + ').</p>'",1)
p.write_text(s, encoding="utf-8")
print("Updated canonical PLE family display names")
