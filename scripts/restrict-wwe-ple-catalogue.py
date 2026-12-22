from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

needle = """        function isAewPleShow(showName) {
"""
insert = """        function isWwePleShow(showName) {
            var fam = pleFamilyName(showName).trim().toLowerCase();
            return [
                'royal rumble', 'wrestlemania', 'summer slam', 'summerslam',
                'survivor series', 'money in the bank', 'elimination chamber',
                'backlash', 'night of champions', 'crown jewel', 'clash at the castle',
                'clash at the castle: scotland', 'bad blood', 'hell in a cell',
                'extreme rules', 'payback', 'fastlane', 'tlc', 'tables ladders chairs',
                'great balls of fire', 'roadblock', 'stomping grounds', 'super showdown',
                'greatest royal rumble', 'king of the ring', 'queen of the ring',
                'evolution', 'wwe evolution', 'wrestlepalooza', 'unforgiven',
                'judgment day', 'judgment day', 'no mercy', 'no way out',
                'armageddon', 'vengeance', 'cyber sunday', 'one night stand',
                'december to dismember', 'new years revolution', 'the great american bash',
                'breaking point', 'bragging rights', 'fatal 4-way', 'capital punishment',
                'over the limit', 'the bash', 'night of the fight', 'pay-per-view',
                'saturday night main event', 'snme', 'worlds collide'
            ].indexOf(fam) !== -1;
        }

        function isAewPleShow(showName) {
"""
if (!s.includes(needle)) throw new Error("Не найден блок isAewPleShow");
s = s.replace(needle, insert, 1);

const old = """            if (promo.id === 'wwe') return ALL_PROMO_WEEKLY.indexOf(showName) === -1 && !isAewPleShow(showName) && !isAaaPleShow(showName) && !isTnaPleShow(showName) && !isNjpWPleShow(showName);
"""
const neu = """            if (promo.id === 'wwe') return isWwePleShow(showName) || isNxtPleFamily(pleFamilyName(showName));
"""
if (!s.includes(old)) throw new Error("Не найдено старое правило WWE");
s = s.replace(old, neu, 1);

p.write_text(s, encoding="utf-8")
print("Старое правило WWE заменено на явный список WWE PLE и специальных шоу.")
