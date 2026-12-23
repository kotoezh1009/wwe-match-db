from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="'Night of Champions 2023': 'https://www.youtube.com/watch?v=OvI2mYYt750'"
new="'Night of Champions 2023': 'https://vksport.vkvideo.ru/video-48868067_456249756'"
if new not in s:
    if old not in s: raise SystemExit("Current Night of Champions 2023 full recording entry not found")
    s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Updated Night of Champions 2023 full-show recording to the supplied VK video.")
