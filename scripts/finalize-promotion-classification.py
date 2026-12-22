from pathlib import Path
p = Path("index.html")
s = p.read_text(encoding="utf-8")

if "function isWwePleShow(showName)" not in s:
    marker = "        function promotionIdForMatch(match) {"
    helper = """        function isWwePleShow(showName) {
            var fam = pleFamilyName(showName).trim().toLowerCase();
            return [
                'royal rumble', 'wrestlemania', 'summer slam', 'summerslam',
                'survivor series', 'money in the bank', 'elimination chamber',
                'backlash', 'night of champions', 'crown jewel', 'clash at the castle',
                'bad blood', 'hell in a cell', 'extreme rules', 'payback', 'fastlane',
                'tlc', 'tables ladders chairs', 'great balls of fire', 'roadblock',
                'stomping grounds', 'super showdown', 'greatest royal rumble',
                'king of the ring', 'queen of the ring', 'evolution', 'wwe evolution',
                'wrestlepalooza', 'unforgiven', 'judgment day', 'no mercy', 'no way out',
                'armageddon', 'vengeance', 'cyber sunday', 'one night stand',
                'december to dismember', 'new years revolution', 'the great american bash',
                'breaking point', 'bragging rights', 'fatal 4-way', 'capital punishment',
                'over the limit', 'the bash', 'saturday night main event', 'snme',
                'worlds collide'
            ].indexOf(fam) !== -1;
        }

"""
    if marker not in s:
        raise SystemExit("Не найдено место для функции классификации WWE")
    s = s.replace(marker, helper + marker, 1)

old = """            const name = String(match && match.show_name || '').trim();
            const legacy = PROMOTIONS.find(function (p) { return p.id !== 'wwe' && promoOwnsShow(p, name); });
            return legacy ? legacy.id : 'wwe';
"""
new = """            const name = String(match && match.show_name || '').trim();
            const legacy = PROMOTIONS.find(function (p) { return p.id !== 'wwe' && promoOwnsShow(p, name); });
            if (legacy) return legacy.id;
            if (match && promoOwnsShow(PROMOTIONS.find(function (p) { return p.id === 'wwe'; }), name)) return 'wwe';
            return null;
"""
if old in s:
    s = s.replace(old, new, 1)

old2 = "            if (promo.id === 'wwe') return ALL_PROMO_WEEKLY.indexOf(showName) === -1 && !isAewPleShow(showName) && !isAaaPleShow(showName) && !isTnaPleShow(showName) && !isNjpWPleShow(showName);"
new2 = "            if (promo.id === 'wwe') return isWwePleShow(showName) || isNxtPleFamily(pleFamilyName(showName));"
if old2 in s:
    s = s.replace(old2, new2, 1)

p.write_text(s, encoding="utf-8")
print("Исправление применено: неизвестные шоу не считаются WWE, список WWE ограничен известными шоу и PLE.")
