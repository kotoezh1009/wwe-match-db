from pathlib import Path
p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """                            <select id="f_promotion_id" class="input" required>
                                <option value="wwe">WWE</option>
"""
new = """                            <select id="f_promotion_id" class="input" required>
                                <option value="" disabled selected>Выберите промоушен</option>
                                <option value="wwe">WWE</option>
"""
if old not in s: raise SystemExit("Не найден список промоушенов в форме")
s = s.replace(old, new, 1)

old2 = """                if (!promoOwnsShow(promo, name, match)) return;
                if (!statsMap || !statsMap[name]) return;
"""
new2 = """                if (!promoOwnsShow(promo, name, match)) return;
                // В каталог PLE попадают только распознанные PLE данного промоушена.
                // Обычные и новые пользовательские названия остаются в общем списке шоу.
                const isPle = promo.id === 'wwe'
                    ? (isWwePleShow(name) || isNxtPleFamily(pleFamilyName(name)))
                    : promo.id === 'aew' ? isAewPleShow(name)
                    : promo.id === 'aaa' ? isAaaPleShow(name)
                    : false;
                if (!isPle) return;
                if (!statsMap || !statsMap[name]) return;
"""
if old2 not in s: raise SystemExit("Не найден фильтр pleFamiliesFor")
s = s.replace(old2, new2, 1)

p.write_text(s, encoding="utf-8")
print("Форма требует явного выбора промоушена; неизвестные названия больше не попадают в каталог PLE.")
