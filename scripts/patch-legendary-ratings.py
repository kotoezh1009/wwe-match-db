from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old_css = """        .rating-pill.rating-pill--purple { background: rgba(168, 85, 247, 0.20); border-color: #a855f7; color: #d8b4fe; }
        .rating-pill.rating-pill--green { background: rgba(34, 197, 94, 0.16); border-color: #22c55e; color: #4ade80; }"""
new_css = """        .rating-pill.rating-pill--purple { background: rgba(168, 85, 247, 0.20); border-color: #a855f7; color: #d8b4fe; }
        .rating-pill.rating-pill--legendary {
            position: relative;
            isolation: isolate;
            overflow: visible;
            color: #fff2bd;
            border: 1px solid #f5c85b;
            background: linear-gradient(110deg, #6e4910 0%, #c18a24 22%, #fff0a6 42%, #b87912 58%, #ffe7a0 74%, #80520f 100%);
            background-size: 240% 100%;
            text-shadow: 0 0 5px rgba(255, 239, 174, .95), 0 0 12px rgba(255, 190, 55, .8);
            box-shadow: 0 0 7px rgba(255, 193, 64, .55), 0 0 17px rgba(255, 174, 36, .28), inset 0 1px 3px rgba(255,255,255,.35);
            animation: legendary-shimmer 3.2s linear infinite, legendary-glow 2.1s ease-in-out infinite;
        }
        .rating-pill.rating-pill--legendary::before,
        .rating-pill.rating-pill--legendary::after {
            position: absolute;
            z-index: 2;
            pointer-events: none;
            color: #fff4bd;
            text-shadow: 0 0 5px #ffd65e, 0 0 10px #ffbd38;
            line-height: 1;
            animation: legendary-sparkle 1.8s ease-in-out infinite;
        }
        .rating-pill.rating-pill--legendary::before {
            content: "✦";
            top: -8px;
            right: -6px;
            font-size: 10px;
        }
        .rating-pill.rating-pill--legendary::after {
            content: "✧";
            bottom: -7px;
            left: -6px;
            font-size: 9px;
            animation-delay: .75s;
        }
        @keyframes legendary-shimmer {
            0% { background-position: 100% 0; }
            100% { background-position: -140% 0; }
        }
        @keyframes legendary-glow {
            0%, 100% { box-shadow: 0 0 6px rgba(255,193,64,.45), 0 0 13px rgba(255,174,36,.22), inset 0 1px 3px rgba(255,255,255,.3); }
            50% { box-shadow: 0 0 10px rgba(255,220,112,.8), 0 0 22px rgba(255,174,36,.42), inset 0 1px 5px rgba(255,255,255,.48); }
        }
        @keyframes legendary-sparkle {
            0%, 100% { opacity: .25; transform: scale(.65) rotate(0deg); }
            45% { opacity: 1; transform: scale(1.2) rotate(22deg); }
        }
        @media (prefers-reduced-motion: reduce) {
            .rating-pill.rating-pill--legendary,
            .rating-pill.rating-pill--legendary::before,
            .rating-pill.rating-pill--legendary::after { animation: none; }
        }
        .rating-pill.rating-pill--green { background: rgba(34, 197, 94, 0.16); border-color: #22c55e; color: #4ade80; }"""
if s.count(old_css) != 1: raise SystemExit(f"rating CSS anchor count: {s.count(old_css)}")
s=s.replace(old_css,new_css)

old_fn = """            if (num > 8.5) return 'rating-pill--purple';
            if (num >= 7) return 'rating-pill--green';"""
new_fn = """            if (num >= 9.5) return 'rating-pill--legendary';
            if (num >= 8.5) return 'rating-pill--purple';
            if (num >= 7) return 'rating-pill--green';"""
if s.count(old_fn) != 1: raise SystemExit(f"rating function anchor count: {s.count(old_fn)}")
s=s.replace(old_fn,new_fn)

p.write_text(s, encoding="utf-8")
print("Legendary gold rating style applied.")
