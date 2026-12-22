from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """            } else {
                let result;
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
                error = result.error;
            }
"""

new = """            } else if (cachedRow) {
                // Матч уже был загружен в общем списке: показываем карточку сразу,
                // не заставляя пользователя ждать повторный запрос к Supabase.
                data = cachedRow;
            } else {
                let result;
                try {
                    result = await withDbTimeout(supabaseClient
                        .from('matches')
                        .select('*')
                        .eq('id', matchId)
                        .maybeSingle(), 3000, { data: null, error: { message: 'timeout' } });
                } catch (e) {
                    result = { data: null, error: { message: (e && e.message) || 'network error' } };
                }
                data = result.data;
                error = result.error;
            }
"""

if old not in s:
    raise SystemExit("Не найден ожидаемый блок загрузки карточки; index.html не изменён.")
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("Карточка матча переведена на приоритет кэша; резервный запрос ограничен 3 секундами.")
