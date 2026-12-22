from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """            color: #fff2bd;
            border: 1px solid #f5c85b;"""
new = """            color: #3b2605;
            font-weight: 800;
            letter-spacing: .01em;
            -webkit-text-stroke: .25px rgba(255, 246, 205, .8);
            border: 1px solid #f5c85b;"""
if s.count(old) != 1:
    raise SystemExit(f"legendary text color anchor expected once, found {s.count(old)}")
s = s.replace(old, new)

old_shadow = """            text-shadow: 0 0 5px rgba(255, 239, 174, .95), 0 0 12px rgba(255, 190, 55, .8);"""
new_shadow = """            text-shadow: 0 1px 0 rgba(255, 247, 211, .75), 0 1px 2px rgba(62, 37, 3, .65);"""
if s.count(old_shadow) != 1:
    raise SystemExit(f"legendary text shadow anchor expected once, found {s.count(old_shadow)}")
s = s.replace(old_shadow, new_shadow)

p.write_text(s, encoding="utf-8")
print("Improved legendary rating number contrast.")
