from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old_purple = """        .rating-pill.rating-pill--purple { background: rgba(168, 85, 247, 0.20); border-color: #a855f7; color: #d8b4fe; }"""
new_purple = """        .rating-pill.rating-pill--purple {
            position: relative;
            isolation: isolate;
            color: #f7edff;
            font-weight: 800;
            letter-spacing: .015em;
            border: 1px solid #b98cff;
            background:
                linear-gradient(180deg, rgba(255,255,255,.18) 0%, transparent 34%, rgba(20,7,43,.22) 100%),
                repeating-linear-gradient(135deg, rgba(255,255,255,.045) 0 1px, transparent 1px 5px),
                linear-gradient(115deg, #281044 0%, #57218a 26%, #8747c5 48%, #542080 72%, #2c124b 100%);
            box-shadow:
                0 0 0 1px rgba(27,10,48,.75),
                0 2px 7px rgba(0,0,0,.32),
                0 0 12px rgba(157,91,225,.28),
                inset 0 1px 2px rgba(255,255,255,.38),
                inset 0 -2px 3px rgba(16,5,31,.48);
            text-shadow: 0 1px 1px rgba(20,5,38,.95), 0 0 5px rgba(232,207,255,.28);
        }"""
if s.count(old_purple) != 1:
    raise SystemExit(f"purple CSS anchor expected once, found {s.count(old_purple)}")
s = s.replace(old_purple, new_purple)

old_legendary = """            color: #3b2605;
            font-weight: 800;
            letter-spacing: .01em;
            -webkit-text-stroke: .25px rgba(255, 246, 205, .8);"""
new_legendary = """            z-index: 1;
            color: #241600;
            font-weight: 900;
            letter-spacing: .015em;
            font-variant-numeric: tabular-nums;
            -webkit-text-stroke: .35px rgba(255, 246, 205, .95);
            paint-order: stroke fill;"""
if s.count(old_legendary) != 1:
    raise SystemExit(f"legendary text anchor expected once, found {s.count(old_legendary)}")
s = s.replace(old_legendary, new_legendary)

old_shadow = """            text-shadow: 0 1px 0 rgba(255, 247, 211, .75), 0 1px 2px rgba(62, 37, 3, .65);"""
new_shadow = """            text-shadow: 0 1px 0 rgba(255, 250, 225, .95), 0 2px 2px rgba(48, 27, 0, .8);"""
if s.count(old_shadow) != 1:
    raise SystemExit(f"legendary shadow anchor expected once, found {s.count(old_shadow)}")
s = s.replace(old_shadow, new_shadow)

p.write_text(s, encoding="utf-8")
print("Sharpened legendary rating text and upgraded purple rating finish.")
