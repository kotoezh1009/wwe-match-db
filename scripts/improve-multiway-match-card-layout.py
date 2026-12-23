from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""        .multiway-participants {
            display: flex;
            flex-wrap: nowrap;
            align-items: center;
            justify-content: center;
            gap: 8px;
            margin-top: 4px;
            width: 100%;
        }
        .multiway-item {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            flex: 1 1 0;
            min-width: 0;
        }"""
new="""        .multiway-participants {
            display: flex;
            flex-wrap: wrap;
            align-items: flex-start;
            justify-content: center;
            gap: 14px;
            margin-top: 10px;
            width: 100%;
        }
        .multiway-item {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
            gap: 8px;
            flex: 1 1 150px;
            min-width: 0;
            max-width: 240px;
            text-align: center;
        }"""
assert s.count(old)==1
s=s.replace(old,new,1)
old="""        .multiway-vs {
            color: var(--text-secondary);
            font-weight: 700;
            text-transform: uppercase;
            font-size: 0.85rem;
        }
        .multiway-photo {
            flex: 0 1 auto;
            min-width: 0;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            line-height: 0;
        }"""
new="""        .multiway-vs {
            color: var(--text-secondary);
            font-weight: 800;
            text-transform: uppercase;
            font-size: 0.9rem;
            align-self: center;
            flex: 0 0 auto;
            padding: 0 2px;
        }
        .multiway-photo {
            flex: 0 1 auto;
            min-width: 0;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            line-height: 0;
            order: 2;
        }
        .multiway-name { order: 1; }
        .multiway-match-kind {
            color: var(--text-secondary);
            font-size: 0.82rem;
            font-weight: 700;
            text-align: center;
            margin-top: 3px;
        }"""
assert s.count(old)==1
s=s.replace(old,new,1)
old="""                items.push('<span class="multiway-item"><span class="multiway-name">' + escapeHtml(part) + '</span><span class="multiway-photo">' + photoHtml + beltHtml + '</span></span>');"""
new="""                items.push('<span class="multiway-item"><span class="multiway-name">' + escapeHtml(part) + '</span><span class="multiway-photo">' + photoHtml + beltHtml + '</span></span>');"""
assert s.count(old)==1
# Keep same markup, visual order is controlled by CSS above.
old="""            const participantsHtml = isRoyalRumbleMatch
                ? '<h1 class="match-card-participants">' + escapeHtml(royalRumbleTitle) + '</h1>'
                : (isMultiwayMatch
                ? renderMultiwayParticipantsHtml(data, multiwayParts)
                : '<h1 class="match-card-participants">' + escapeHtml(data.participants) + '</h1>');"""
new="""            const multiwayKind = isMultiwayMatch && multiwayParts.length > 2
                ? '<div class="multiway-match-kind">' + escapeHtml((multiwayParts.length === 4 ? 'Четырёхсторонний матч' : multiwayParts.length === 3 ? 'Трёхсторонний матч' : multiwayParts.length + '-сторонний матч')) + '</div>'
                : '';
            const participantsHtml = isRoyalRumbleMatch
                ? '<h1 class="match-card-participants">' + escapeHtml(royalRumbleTitle) + '</h1>'
                : (isMultiwayMatch
                ? renderMultiwayParticipantsHtml(data, multiwayParts) + multiwayKind
                : '<h1 class="match-card-participants">' + escapeHtml(data.participants) + '</h1>');"""
assert s.count(old)==1
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Render multiway match participants as name above photo, and show correct multiway match designation")
