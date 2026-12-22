from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
needle="            // Актуальные сведения для Night of Champions 2025."
insert="""            // Гарантируем наличие всех шести матчей Night of Champions 2025
            // даже если Supabase вернул неполный набор или старые строки с отличающимися именами.
            const noc2025Rows = EMBEDDED_MATCHES.filter(function (m) {
                return String(m.show_name || '').trim().toLowerCase() === 'night of champions 2025'
                    && String(m.match_date || '') === '2025-06-28';
            });
            function noc2025ParticipantKey(value) {
                return String(value || '').split(/\\s+vs\\.?\\s+/i).map(function (side) {
                    return side.toLowerCase().replace(/\\(c\\)/gi, '').replace(/[^a-z0-9а-яё]+/gi, '').trim();
                }).sort().join('|');
            }
            noc2025Rows.forEach(function (embedded) {
                const key = noc2025ParticipantKey(embedded.participants);
                const existing = (allMatches || []).find(function (row) {
                    return String(row.show_name || '').trim().toLowerCase() === 'night of champions 2025'
                        && String(row.match_date || '') === '2025-06-28'
                        && noc2025ParticipantKey(row.participants) === key;
                });
                if (!existing) {
                    embedded.promotion_id = 'wwe';
                    allMatches.push(embedded);
                } else {
                    existing.rating_cagematch = embedded.rating_cagematch;
                    existing.notes = embedded.notes;
                    if (!existing.match_type) existing.match_type = embedded.match_type;
                    if (!existing.championship && embedded.championship) existing.championship = embedded.championship;
                }
            });
"""
if s.count(needle) != 1:
    raise SystemExit(f"Expected one insertion point, found {s.count(needle)}")
s=s.replace(needle,insert+needle,1)
p.write_text(s,encoding="utf-8")
print("Ensured six Night of Champions 2025 records and their editorial data survive Supabase merging.")
