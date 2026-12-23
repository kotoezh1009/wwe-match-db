from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""                const leftSide = sides[0] || '';
                leftNames = wrestlerNamesFromSide(leftSide).map(function (p) { return p.name; });
                rightNames = [];
                sides.slice(1).forEach(function (opponent) {"""
new="""                const leftSide = sides[0] || '';
                const rightSide = sides.slice(1).join(' vs ');
                leftNames = wrestlerNamesFromSide(leftSide).map(function (p) { return p.name; });
                rightNames = [];
                sides.slice(1).forEach(function (opponent) {"""
assert s.count(old)==1
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Restore rightSide variable used by champion marker parsing; this ReferenceError prevented edit modal from opening")
