from pathlib import Path
import re

p = Path("index.html")
s = p.read_text(encoding="utf-8")

updates = {
    "embedded-noc2025-cody-orton": {
        "rating": "7.32",
        "notes": "Предыстория: Коди Роудс и Рэнди Ортон хорошо знают друг друга — когда-то Ортон был для Коди наставником. После возвращения Роудса в WWE их пути снова пересеклись, а теперь оба дошли до финала King of the Ring 2025."
    },
    "embedded-noc2025-rhea-raquel": {
        "rating": "7.14",
        "notes": "Предыстория: Рея Рипли и Ракель Родригес давно знакомы по совместным выступлениям и противостояниям в WWE. Их конфликт перерос в личное соперничество, для которого обычного одиночного матча уже недостаточно."
    },
    "embedded-noc2025-sami-kross": {
        "rating": "5.26",
        "notes": "Предыстория: Каррион Кросс пытается заставить Сэми Зейна усомниться в собственных принципах и выбрать более жестокий путь. Зейн не принимает его взгляды, и напряжение между ними постепенно нарастает."
    },
    "embedded-noc2025-solo-jacob": {
        "rating": "5.44",
        "notes": "Предыстория: Соло Сикоа и Джейкоб Фату — родственники и бывшие союзники по Bloodline. Их отношения испортились из-за борьбы за влияние в группировке, а теперь Фату предстоит встретиться с Соло в защите титула США."
    },
    "embedded-noc2025-jade-asuka": {
        "rating": "4.09",
        "notes": "Предыстория: Джейд Каргилл и Аска прошли через турнир Queen of the Ring 2025 и добрались до финала. На кону — корона турнира и возможность заявить о себе как о главной претендентке на вершине женского дивизиона."
    },
    "embedded-noc2025-cena-punk": {
        "rating": "6.23",
        "notes": "Предыстория: Джон Сина и Си-Эм Панк связаны одной из самых известных историй соперничества WWE. Их противостояние неоднократно пересекалось с борьбой за главный титул компании, и на Night of Champions они встречаются вновь."
    }
}

# Update the six embedded records without changing their identifiers or other fields.
for match_id, values in updates.items():
    pattern = re.compile(r'(\{"id":"' + re.escape(match_id) + r'".*?"rating_cagematch":)([^,]+)(,"rating_wmd":.*?,"notes":")(.*?)("\})')
    s, count = pattern.subn(
        lambda m: m.group(1) + values["rating"] + m.group(3) + values["notes"].replace("\\", "\\\\").replace('"', '\\"') + m.group(5),
        s, count=1, flags=re.S
    )
    if count != 1:
        raise SystemExit(f"Could not uniquely update {match_id}: {count}")

# Apply the editorial metadata to rows loaded from Supabase as well as the embedded fallback.
anchor = "            populateShowFilter(allMatches);"
overlay = r'''            // Актуальные сведения для Night of Champions 2025.
            // Применяются также к строкам Supabase, если они уже существуют в общей базе.
            const noc2025Editorial = {
                'Cody Rhodes vs Randy Orton': { rating_cagematch: 7.32, notes: 'Предыстория: Коди Роудс и Рэнди Ортон хорошо знают друг друга — когда-то Ортон был для Коди наставником. После возвращения Роудса в WWE их пути снова пересеклись, а теперь оба дошли до финала King of the Ring 2025.' },
                'Rhea Ripley vs Raquel Rodriguez': { rating_cagematch: 7.14, notes: 'Предыстория: Рея Рипли и Ракель Родригес давно знакомы по совместным выступлениям и противостояниям в WWE. Их конфликт перерос в личное соперничество, для которого обычного одиночного матча уже недостаточно.' },
                'Sami Zayn vs Karrion Kross': { rating_cagematch: 5.26, notes: 'Предыстория: Каррион Кросс пытается заставить Сэми Зейна усомниться в собственных принципах и выбрать более жестокий путь. Зейн не принимает его взгляды, и напряжение между ними постепенно нарастает.' },
                'Solo Sikoa vs Jacob Fatu': { rating_cagematch: 5.44, notes: 'Предыстория: Соло Сикоа и Джейкоб Фату — родственники и бывшие союзники по Bloodline. Их отношения испортились из-за борьбы за влияние в группировке, а теперь Фату предстоит встретиться с Соло в защите титула США.' },
                'Jade Cargill vs Asuka': { rating_cagematch: 4.09, notes: 'Предыстория: Джейд Каргилл и Аска прошли через турнир Queen of the Ring 2025 и добрались до финала. На кону — корона турнира и возможность заявить о себе как о главной претендентке на вершине женского дивизиона.' },
                'John Cena vs CM Punk': { rating_cagematch: 6.23, notes: 'Предыстория: Джон Сина и Си-Эм Панк связаны одной из самых известных историй соперничества WWE. Их противостояние неоднократно пересекалось с борьбой за главный титул компании, и на Night of Champions они встречаются вновь.' }
            };
            (allMatches || []).forEach(function (row) {
                if (String(row.show_name || '').toLowerCase() !== 'night of champions 2025') return;
                const editorial = noc2025Editorial[String(row.participants || '')];
                if (!editorial) return;
                row.rating_cagematch = editorial.rating_cagematch;
                row.notes = editorial.notes;
            });

'''
if s.count(anchor) != 1:
    raise SystemExit("Could not find unique load completion anchor")
s = s.replace(anchor, overlay + anchor, 1)

p.write_text(s, encoding="utf-8")
print("Updated Cagematch ratings and spoiler-free match notes for all six Night of Champions 2025 matches.")
