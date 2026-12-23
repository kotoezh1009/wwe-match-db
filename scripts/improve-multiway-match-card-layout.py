from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""        .multiway-participants {
            display: flex;
            flex-wrap: wrap;
            align-items: flex-start;
            justify-content: center;
            gap: 14px;
            margin-top: 10px;
            width: 100%;
        }
        .multiway-item {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
            gap: 8px;
            flex: 1 1 150px;
            min-width: 0;
            max-width: 240px;
            text-align: center;
        }"""
new="""        .multiway-participants {
            display: flex;
            flex-direction: column;
            flex-wrap: nowrap;
            align-items: center;
            justify-content: flex-start;
            gap: 8px;
            margin-top: 10px;
            width: 100%;
        }
        .multiway-item {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
            gap: 8px;
            width: 100%;
            min-width: 0;
            max-width: 100%;
            text-align: center;
        }"""
assert s.count(old)==1
s=s.replace(old,new,1)
old="""        .multiway-vs {
            color: var(--text-secondary);
            font-weight: 800;
            text-transform: uppercase;
            font-size: 0.9rem;
            align-self: center;
            flex: 0 0 auto;
            padding: 0 2px;
        }"""
new="""        .multiway-vs {
            display: block;
            color: var(--text-secondary);
            font-weight: 900;
            text-transform: uppercase;
            font-size: 1rem;
            line-height: 1;
            text-align: center;
            align-self: center;
            flex: 0 0 auto;
            padding: 2px 0;
            width: 100%;
        }"""
assert s.count(old)==1
s=s.replace(old,new,1)
old="""        .multiway-photo {
            flex: 0 1 auto;
            min-width: 0;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            line-height: 0;
            order: 2;
        }
        .multiway-name { order: 1; }"""
new="""        .multiway-photo {
            display: flex;
            flex-direction: row;
            align-items: center;
            justify-content: center;
            gap: 8px;
            width: 100%;
            min-width: 0;
            line-height: 0;
            order: 2;
        }
        .multiway-name {
            display: block;
            width: 100%;
            order: 1;
            text-align: center;
        }"""
assert s.count(old)==1
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Stack all multiway participants vertically with one centered vs separator between every participant; enforce name above photo")
