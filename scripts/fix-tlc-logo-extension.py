from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
s=s.replace("assets/wrestlers/wwe-tlc-logo.png","assets/wrestlers/wwe-tlc-logo.jpg")
p.write_text(s,encoding="utf-8")
