from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
marker="            // Актуальные сведения для Night of Champions 2025."
positions=[]
start=0
while True:
    i=s.find(marker,start)
    if i<0: break
    positions.append(i); start=i+1
if len(positions)!=2:
    raise SystemExit(f"Expected exactly 2 duplicated editorial blocks, found {len(positions)}; no changes made.")
a=positions[1]
end_marker="            populateShowFilter(allMatches);"
b=s.find(end_marker,a)
if b<0:
    raise SystemExit("Could not find end of duplicate block; no changes made.")
s=s[:a]+s[b:]
p.write_text(s,encoding="utf-8")
print("Removed duplicate Night of Champions 2025 editorial block.")
