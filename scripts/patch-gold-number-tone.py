from pathlib import Path
p = Path("index.html")
s = p.read_text(encoding="utf-8")
old = """            color: #fff1c4;
            font-weight: 900;
            letter-spacing: .015em;
            font-variant-numeric: tabular-nums;
            -webkit-text-stroke: .55px rgba(126, 78, 13, .95);
            paint-order: stroke fill;"""
new = """            color: #9a6416;
            font-weight: 900;
            letter-spacing: .015em;
            font-variant-numeric: tabular-nums;
            -webkit-text-stroke: .3px rgba(255, 239, 183, .98);
            paint-order: stroke fill;"""
if s.count(old) != 1:
    raise SystemExit(f"Expected one legendary text style, found {s.count(old)}")
s = s.replace(old, new)
old_shadow = """            text-shadow: 0 1px 0 rgba(255, 255, 239, .75), 0 1px 2px rgba(91, 55, 7, .72), 0 0 3px rgba(255, 239, 184, .45);"""
new_shadow = """            text-shadow: 0 1px 0 rgba(255, 250, 224, .95), 0 1px 2px rgba(116, 72, 12, .32), 0 0 4px rgba(255, 239, 184, .5);"""
if s.count(old_shadow) != 1:
    raise SystemExit(f"Expected one legendary text shadow, found {s.count(old_shadow)}")
s = s.replace(old_shadow, new_shadow)
p.write_text(s, encoding="utf-8")
print("Adjusted legendary rating numerals to crisp warm gold, without near-black edging.")
