from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""        function pleFamilyKey(showName) {
            return pleFamilyName(showName).normalize('NFKC').toLocaleLowerCase().replace(/\\s+/g, ' ').trim();
        }"""
new="""        function pleFamilyKey(showName) {
            const family = pleFamilyName(showName).normalize('NFKC').toLocaleLowerCase().replace(/\\s+/g, ' ').trim();
            if (/^tlc\\s*[:\\-]/i.test(family) || family === 'tables, ladders & chairs') return 'tlc';
            return family;
        }"""
assert s.count(old)==1
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Normalize the 2014 TLC subtitle into the TLC series")
