from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old='<button type="button" class="btn btn-sm participants-add-btn" data-add-side="left">+ Участник</button>'
new='<button type="button" class="btn btn-sm participants-add-btn" data-add-side="left">+ Добавить противника</button>'
assert s.count(old)==1
s=s.replace(old,new,1)
needle="""        .participant-row {
            display: flex;
            gap: 6px;
            align-items: flex-start;
            margin-bottom: 8px;
        }"""
replacement=needle+"""
        /* Каждый следующий рестлер справа — отдельный соперник, визуально разделённый vs. */
        #participantsRightList .participant-row + .participant-row {
            position: relative;
            margin-top: 25px;
        }
        #participantsRightList .participant-row + .participant-row::before {
            content: 'vs';
            position: absolute;
            left: 0;
            top: -23px;
            color: var(--text-secondary);
            font-weight: 900;
            font-style: italic;
            line-height: 18px;
        }"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
p.write_text(s,encoding="utf-8")
print("Rename left participant button and visually insert vs between each additional opponent row")
