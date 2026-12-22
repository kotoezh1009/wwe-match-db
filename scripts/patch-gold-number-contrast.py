from pathlib import Path
p = Path("index.html")
s = p.read_text(encoding="utf-8")
old = """            color: #241600;
            font-weight: 900;
            letter-spacing: .015em;
            font-variant-numeric: tabular-nums;
            -webkit-text-stroke: .35px rgba(255, 246, 205, .95);
            paint-order: stroke fill;"""
new = """            color: #fff1c4;
            font-weight: 900;
            letter-spacing: .015em;
            font-variant-numeric: tabular-nums;
            -webkit-text-stroke: .55px rgba(126, 78, 13, .95);
            paint-order: stroke fill;"""
if s.count(old) != 1:
    raise SystemExit(f"gold text style anchor expected once, found {s.count(old)}")
s = s.replace(old, new)
old_shadow = """            text-shadow: 0 1px 0 rgba(255, 250, 225, .95), 0 2px 2px rgba(48, 27, 0, .8);"""
new_shadow = """            text-shadow: 0 1px 0 rgba(255, 255, 239, .75), 0 1px 2px rgba(91, 55, 7, .72), 0 0 3px rgba(255, 239, 184, .45);"""
if s.count(old_shadow) != 1:
    raise SystemExit(f"gold text shadow anchor expected once, found {s.count(old_shadow)}")
s = s.replace(old_shadow, new_shadow)
p.write_text(s, encoding="utf-8")
print("Changed legendary rating numerals to crisp champagne gold with a bronze outline.")
