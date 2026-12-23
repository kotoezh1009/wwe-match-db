from pathlib import Path
p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """                const resp = await fetch(SUPABASE_URL + '/auth/v1/token?grant_type=refresh_token', {
                    method: 'POST',
                    headers: { 'apikey': SUPABASE_PUBLISHABLE_KEY, 'Content-Type': 'application/json' },
                    body: JSON.stringify({ refresh_token: current.refresh_token })
                });"""
new = """                const refreshController = new AbortController();
                const refreshTimer = setTimeout(function () { refreshController.abort(); }, 12000);
                let resp;
                try {
                    resp = await fetch(SUPABASE_URL + '/auth/v1/token?grant_type=refresh_token', {
                        method: 'POST',
                        headers: { 'apikey': SUPABASE_PUBLISHABLE_KEY, 'Content-Type': 'application/json' },
                        body: JSON.stringify({ refresh_token: current.refresh_token }),
                        signal: refreshController.signal
                    });
                } finally {
                    clearTimeout(refreshTimer);
                }"""
assert s.count(old) == 1, "refreshSession fetch block not found"
s = s.replace(old, new, 1)

old2 = """            const options = { method: method, headers: headers };
            if (body !== undefined && body !== null) options.body = JSON.stringify(body);
            let resp;
            try {
                resp = await fetch(SUPABASE_URL + '/rest/v1/' + path, options);
            } catch (e) {
                return { data: null, error: { message: (e && e.message) ? String(e.message) : String(e) } };
            }
            const data = await parseBodySafe(resp);"""
new2 = """            if (body !== undefined && body !== null) optionsBody = JSON.stringify(body);
            const requestBody = (body !== undefined && body !== null) ? JSON.stringify(body) : undefined;
            let resp = null;
            let lastRequestError = null;
            // Each Supabase request has a real abort timeout. GET and PATCH can be retried
            // once after transient network failure; PATCH is idempotent for the same payload.
            const maxAttempts = (method === 'GET' || method === 'HEAD' || method === 'PATCH') ? 2 : 1;
            for (let attempt = 1; attempt <= maxAttempts; attempt++) {
                const controller = new AbortController();
                const timer = setTimeout(function () { controller.abort(); }, 12000);
                const options = { method: method, headers: headers, signal: controller.signal };
                if (requestBody !== undefined) options.body = requestBody;
                try {
                    resp = await fetch(SUPABASE_URL + '/rest/v1/' + path, options);
                    lastRequestError = null;
                    break;
                } catch (e) {
                    lastRequestError = e;
                    if (attempt < maxAttempts) {
                        await new Promise(function (resolve) { setTimeout(resolve, 350); });
                    }
                } finally {
                    clearTimeout(timer);
                }
            }
            if (!resp) {
                const timedOut = lastRequestError && lastRequestError.name === 'AbortError';
                return { data: null, error: { message: timedOut
                    ? 'Supabase не ответил за 12 секунд (' + method + '). Повторная попытка тоже не удалась.'
                    : ((lastRequestError && lastRequestError.message) ? String(lastRequestError.message) : 'Сетевая ошибка при обращении к Supabase.') } };
            }
            const data = await parseBodySafe(resp);"""
# Correct avoid unused optionsBody typo in new code
new2 = new2.replace("            if (body !== undefined && body !== null) optionsBody = JSON.stringify(body);\n","")
assert s.count(old2) == 1, "restRequest fetch block not found"
s = s.replace(old2, new2, 1)

old3 = """            async function saveWithTimeout(p) {
                return await withDbTimeout(saveMatchPayload(p), 20000,
                    { data: null, error: { message: 'Сервер не ответил за 20 секунд. Проверьте связь и попробуйте ещё раз.' } });
            }"""
new3 = """            async function saveWithTimeout(p) {
                return await withDbTimeout(saveMatchPayload(p), 38000,
                    { data: null, error: { message: 'Сохранение не завершилось за 38 секунд. Запросы к Supabase теперь имеют собственный таймаут и повтор для безопасных операций. Проверьте соединение и попробуйте ещё раз.' } });
            }"""
assert s.count(old3) == 1, "saveWithTimeout block not found"
s = s.replace(old3, new3, 1)

p.write_text(s, encoding="utf-8")
print("Patched Supabase request timeouts/retries and save timeout")
