from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """            const embeddedMatch = embeddedMatchById(matchId);
            const cachedRow = fallbackRow || recentSavedMatches[String(matchId)] || null;
            let data = null;"""
new = """            const embeddedMatch = embeddedMatchById(matchId);
            // Карточка может открываться в новой вкладке, где recentSavedMatches пуст.
            // Используем общий кэш списка матчей как резервный источник по ID.
            const cachedRows = readMatchesCache() || [];
            const cachedRow = fallbackRow
                || recentSavedMatches[String(matchId)]
                || cachedRows.find(function (m) { return String(m.id) === String(matchId); })
                || (allMatches || []).find(function (m) { return String(m.id) === String(matchId); })
                || null;
            let data = null;"""
if s.count(old) != 1: raise SystemExit("Could not uniquely locate cachedRow block")
s = s.replace(old, new)

old = """                let result = await withDbTimeout(supabaseClient
                    .from('matches')
                    .select('*')
                    .eq('id', matchId)
                    .maybeSingle(), 5000, { data: null, error: { message: 'timeout' } });
                if (result.error) {
                    await new Promise(function (r) { setTimeout(r, 600); });
                    result = await withDbTimeout(supabaseClient
                        .from('matches')
                        .select('*')
                        .eq('id', matchId)
                        .maybeSingle(), 7000, { data: null, error: { message: 'timeout' } });
                }
                data = result.data;
                error = result.error;"""
new = """                let result;
                try {
                    result = await withDbTimeout(supabaseClient
                        .from('matches')
                        .select('*')
                        .eq('id', matchId)
                        .maybeSingle(), 9000, { data: null, error: { message: 'timeout' } });
                    if (result.error) {
                        await new Promise(function (r) { setTimeout(r, 800); });
                        result = await withDbTimeout(supabaseClient
                            .from('matches')
                            .select('*')
                            .eq('id', matchId)
                            .maybeSingle(), 12000, { data: null, error: { message: 'timeout' } });
                    }
                } catch (e) {
                    result = { data: null, error: { message: (e && e.message) || 'network error' } };
                }
                data = result.data;
                error = result.error;"""
if s.count(old) != 1: raise SystemExit("Could not uniquely locate detail query block")
s = s.replace(old, new)

p.write_text(s, encoding="utf-8")
print("Match detail cache/retry patch applied.")
