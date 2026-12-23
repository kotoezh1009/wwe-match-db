from pathlib import Path
import re
p=Path("index.html")
s=p.read_text(encoding="utf-8")
marker='{"id":"embedded-noc2025-cody-orton"'
if marker not in s: raise SystemExit("Night of Champions 2025 anchor not found")
records = [
{"id":"embedded-noc2023-rollins-styles","match_date":"2023-05-27","show_name":"Night of Champions 2023","participants":"Seth Rollins vs AJ Styles","match_type":"World Heavyweight Championship Tournament Final Match","championship":"World Heavyweight Championship","rating_cagematch":7.59,"rating_wmd":None,"recording_url":None,"source_url":"https://www.cagematch.net/?id=1&nr=362442","notes":"Предыстория: финал турнира за вакантный титул World Heavyweight Championship. Победитель должен стать первым обладателем нового чемпионского пояса."},
{"id":"embedded-noc2023-trish-becky","match_date":"2023-05-27","show_name":"Night of Champions 2023","participants":"Trish Stratus vs Becky Lynch","match_type":"Singles Match","championship":None,"rating_cagematch":5.72,"rating_wmd":None,"recording_url":None,"source_url":"https://www.cagematch.net/?id=1&nr=362442","notes":"Предыстория: Триш Стратус предала Бекки Линч и вмешалась в её дела после WrestleMania. Их конфликт перерос в личное противостояние."},
{"id":"embedded-noc2023-gunther-ali","match_date":"2023-05-27","show_name":"Night of Champions 2023","participants":"Gunther vs Mustafa Ali","match_type":"WWE Intercontinental Championship Match","championship":"WWE Intercontinental Championship","rating_cagematch":7.36,"rating_wmd":None,"recording_url":None,"source_url":"https://www.cagematch.net/?id=1&nr=362442","notes":"Предыстория: Мустафа Али получил шанс на титул после победы в баттл-рояле на Raw. Гюнтер подходит к защите как доминирующий чемпион."},
{"id":"embedded-noc2023-asuka-bianca","match_date":"2023-05-27","show_name":"Night of Champions 2023","participants":"Asuka vs Bianca Belair","match_type":"WWE RAW Women's Championship Match","championship":"WWE RAW Women's Championship","rating_cagematch":6.46,"rating_wmd":None,"recording_url":None,"source_url":"https://www.cagematch.net/?id=1&nr=362442","notes":"Предыстория: после WrestleMania соперничество Аски и Бьянки Белэр продолжилось. Чемпионка Raw готовится к новой защите против одной из самых опасных претенденток."},
{"id":"embedded-noc2023-rhea-natalya","match_date":"2023-05-27","show_name":"Night of Champions 2023","participants":"Rhea Ripley vs Natalya","match_type":"WWE SmackDown Women's Championship Match","championship":"WWE SmackDown Women's Championship","rating_cagematch":None,"rating_wmd":None,"recording_url":None,"source_url":"https://www.cagematch.net/?id=1&nr=362442","notes":"Предыстория: Наталья получает возможность бросить вызов Рее Рипли за чемпионство SmackDown. Рядом с чемпионкой находится Доминик Мистерио."},
{"id":"embedded-noc2023-lesnar-cody","match_date":"2023-05-27","show_name":"Night of Champions 2023","participants":"Brock Lesnar vs Cody Rhodes","match_type":"Singles Match","championship":None,"rating_cagematch":6.33,"rating_wmd":None,"recording_url":"https://www.youtube.com/watch?v=c5z3adB7yqc","source_url":"https://www.cagematch.net/?id=1&nr=362442","notes":"Предыстория: после столкновения на Backlash Брок Леснар и Коди Роудс продолжают своё противостояние. Коди выходит на матч с травмированной рукой."},
{"id":"embedded-noc2023-owens-zayn-bloodline","match_date":"2023-05-27","show_name":"Night of Champions 2023","participants":"Kevin Owens & Sami Zayn vs Roman Reigns & Solo Sikoa","match_type":"Undisputed WWE Tag Team Championship Match","championship":"Undisputed WWE Tag Team Championship","rating_cagematch":8.41,"rating_wmd":None,"recording_url":"https://www.youtube.com/watch?v=xa9w3Jkrpos","source_url":"https://www.cagematch.net/?id=1&nr=362442","notes":"Предыстория: Кевин Оуэнс и Сами Зейн продолжают противостоять Bloodline. Роман Рейнс объединяется с Соло Сикоа, чтобы попытаться вернуть командные чемпионства группировке."}
]
import json
blob=",".join(json.dumps(x,ensure_ascii=False,separators=(",",":")) for x in records)+","
if "embedded-noc2023-rollins-styles" not in s:
    s=s.replace(marker,blob+marker,1)
s=s.replace("'night of champions 2023': 7.36","'night of champions 2023': 7.35")
s=s.replace("'Night of Champions 2025': 'https://vkvideo.ru/video-222239091_456243559',","'Night of Champions 2025': 'https://vkvideo.ru/video-222239091_456243559', 'Night of Champions 2023': 'https://www.youtube.com/watch?v=OvI2mYYt750',")
p.write_text(s,encoding="utf-8")
print("Inserted 7 match records; configured official full-show highlights player.")
