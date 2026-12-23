from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""                // Вставка могла пройти, но representation отфильтрован RLS — ищем строку публичным чтением.
                if (result.error && /expected a single row, got 0/i.test(String(result.error.message || ''))) {
                    try {
                        const probe = await supabaseClient.from('matches').select('*')
                            .eq('match_date', p.match_date)
                            .eq('show_name', p.show_name)
                            .order('created_at', { ascending: false });
                        if (!probe.error && Array.isArray(probe.data)) {
                            const hit = probe.data.find(function (m) { return rowMatchesPayload(m, p); });
                            if (hit) {
                                savedRow = hit;
                                if (editingMatchId && !isUuidId(editingMatchId)) savedEmbeddedCopyId = hit.id;
                                return { data: hit, error: null };
                            }
                        }
                    } catch (_) {}
                }
                return result;"""
new="""                // POST может быть принят базой, но ответ потеряться по дороге до браузера.
                // При любой ошибке после INSERT проверяем запись по ключевым данным и полному payload,
                // прежде чем показывать ошибку или предлагать повторное сохранение.
                if (result.error) {
                    try {
                        const probe = await withDbTimeout(
                            supabaseClient.from('matches').select('*')
                                .eq('match_date', p.match_date)
                                .eq('show_name', p.show_name)
                                .order('created_at', { ascending: false }),
                            12000,
                            { data: null, error: { message: 'Не удалось проверить результат INSERT после сетевой ошибки.' } }
                        );
                        if (!probe.error && Array.isArray(probe.data)) {
                            const hit = probe.data.find(function (m) { return rowMatchesPayload(m, p); });
                            if (hit) {
                                savedRow = hit;
                                if (editingMatchId && !isUuidId(editingMatchId)) savedEmbeddedCopyId = hit.id;
                                return { data: hit, error: null };
                            }
                        }
                    } catch (_) {}
                    const message = String(result.error.message || '');
                    if (/failed to fetch|network|load failed|timeout|abort/i.test(message)) {
                        return { data: null, error: { message: 'Соединение оборвалось во время сохранения. Я проверил базу на наличие этой версии матча, но не смог подтвердить запись. Не нажимайте «Сохранить» повторно, пока не проверите список матчей. Подробность: ' + message } };
                    }
                }
                return result;"""
assert s.count(old)==1
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Verify database after ambiguous POST failures to prevent false errors and duplicate inserts")
