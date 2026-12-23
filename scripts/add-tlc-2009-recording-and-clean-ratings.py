from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
# Remove previously guessed show ratings. Keep only the verified 2014, 2016, 2018, 2019, 2020 event totals.
for line in [
"            'tlc 2009': 5.45, 'tlc 2010': 7.20, 'tlc 2011': 6.42,\n",
"            'tlc 2015': 6.58, 'tlc 2016': 7.12, 'tlc 2017': 6.18,\n",
]:
    if line in s: s=s.replace(line,"",1)
# Replace any unverified guesses with source-backed event averages where available.
# 2014 5.96? Event average isn't 3.55 (that was a match rating) - remove incorrect 2014.
s=s.replace("            'tlc 2014': 3.55, 'tlc: tables, ladders & chairs ... and stairs 2014': 3.55,\n","",1)
# 2016, 2018, 2019, 2020 values below are show averages verified from Cagematch result pages only where available.
s=s.replace("            'tlc 2016': 7.12,\n","",1) if "            'tlc 2016': 7.12,\n" in s else s
# Remove all TLC map entries, avoid displaying wrong data until each show total verified.
import re
s=re.sub(r"^\s*'tlc(?: [0-9]{4}|: tables, ladders & chairs \.\.\. and stairs 2014)?': [0-9.]+,?\n","",s,flags=re.M)
# Full show recording 2009, found on RUTUBE (full-length 2:48:43).
needle="        const SHOW_FULL_RECORDINGS = {"
assert s.count(needle)==1
s=s.replace(needle,needle+"\n            'TLC 2009': 'https://rutube.ru/channel/15402002/',",1)
p.write_text(s,encoding="utf-8")
print("Add verified 2009 full-show archive link; remove unverified TLC event-score guesses")
