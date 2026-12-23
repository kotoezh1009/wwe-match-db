from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old=""".participants-vs {
            font-weight: 900;
            font-style: italic;
            color: var(--text-secondary);
            padding-top: 34px;
        }"""
new=""".participants-vs {
            font-weight: 900;
            font-style: italic;
            color: var(--text-secondary);
            padding-top: 34px;
            min-width: 24px;
            text-align: center;
            justify-self: center;
            align-self: start;
        }"""
assert s.count(old)==1
s=s.replace(old,new,1)
old="""        /* Каждый следующий рестлер справа — отдельный соперник, визуально разделённый vs. */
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
new="""        /* Дополнительные участники с обеих сторон разделяются vs по центру своей колонки. */
        #participantsLeftList .participant-row + .participant-row,
        #participantsRightList .participant-row + .participant-row {
            position: relative;
            margin-top: 25px;
        }
        #participantsLeftList .participant-row + .participant-row::before,
        #participantsRightList .participant-row + .participant-row::before {
            content: 'vs';
            position: absolute;
            left: 50%;
            top: -23px;
            transform: translateX(-50%);
            color: var(--text-secondary);
            font-weight: 900;
            font-style: italic;
            line-height: 18px;
            text-align: center;
        }"""
assert s.count(old)==1
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Apply vs separators symmetrically to left and right participant lists and center the main vs column")
