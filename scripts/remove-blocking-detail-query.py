from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """            } else if (embeddedMatch) {
                data = embeddedMatch;
                try {
                    const byKey = await withDbTimeout(supabaseClient.from('matches').select('*')
                        .eq('match_date', embeddedMatch.match_date)
                        .eq('show_name', embeddedMatch.show_name), 4000, { data: null, error: { message: 'timeout' } });
                    if (!byKey.error && byKey.data) {
                        const k = embeddedMatchKey(embeddedMatch);
                        const copy = byKey.data.find(function (m) { return embeddedMatchKey(m) === k; });
                        if (copy) {
                            data = copy;
                            if (String(embeddedMatch.id || '').indexOf('embedded-ss-') === 0 && embeddedMatch.recording_url) {
                                data = Object.assign({}, copy, { recording_url: embeddedMatch.recording_url });
                            }
                        }
                    }
                } catch (e) { /* fall back to the embedded copy */ }
                if (cachedRow) data = Object.assign({}, data, cachedRow);
"""
new = """            } else if (embeddedMatch) {
                // Встроенная запись уже содержит данные для карточки. Не ждём сеть:
                // актуальные строки из Supabase будут получены общим фоновым обновлением.
                data = cachedRow ? Object.assign({}, embeddedMatch, cachedRow) : embeddedMatch;
"""
if old not in s:
    raise SystemExit("Не найден точный блок embeddedMatch; файл не изменён.")
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("Убрано ожидание Supabase при открытии встроенной карточки.")
