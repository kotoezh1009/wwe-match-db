from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
start=s.index("        async function restRequest(method, path, body, extraHeaders) {")
end=s.index("        async function executeBuilder(state) {", start)
old=s[start:end]
new="""        async function restRequest(method, path, body, extraHeaders) {
            let token = SUPABASE_PUBLISHABLE_KEY;
            const isWrite = method !== 'GET' && method !== 'HEAD';
            if (isWrite) {
                const valid = await getValidSession();
                if (!valid || !valid.access_token) {
                    return { data: null, error: { message: 'Сессия администратора истекла — войдите заново.' } };
                }
                token = valid.access_token;
            }
            const headers = {
                'apikey': SUPABASE_PUBLISHABLE_KEY,
                'Authorization': 'Bearer ' + token,
                'Content-Type': 'application/json'
            };
            if (extraHeaders) Object.keys(extraHeaders).forEach(function (k) { headers[k] = extraHeaders[k]; });
            const requestBody = (body !== undefined && body !== null) ? JSON.stringify(body) : undefined;
            // Записи могут обрабатываться дольше чтения, особенно когда Supabase просыпается
            // после простоя. Таймер действует до полного чтения ответа, а не только до headers.
            const timeoutMs = (method === 'POST' || method === 'PATCH' || method === 'DELETE') ? 60000 : 20000;
            const maxAttempts = (method === 'GET' || method === 'HEAD' || method === 'PATCH') ? 2 : 1;
            let lastRequestError = null;
            for (let attempt = 1; attempt <= maxAttempts; attempt++) {
                const controller = new AbortController();
                const timer = setTimeout(function () { controller.abort(); }, timeoutMs);
                try {
                    const options = { method: method, headers: headers, signal: controller.signal };
                    if (requestBody !== undefined) options.body = requestBody;
                    const resp = await fetch(SUPABASE_URL + '/rest/v1/' + path, options);
                    const data = await parseBodySafe(resp);
                    if (!resp.ok) {
                        return { data: null, error: { message: parseErrorMessage(data, resp.status), code: (data && data.code) ? data.code : String(resp.status) } };
                    }
                    return { data: data, error: null };
                } catch (e) {
                    lastRequestError = e;
                    if (attempt < maxAttempts) await new Promise(function (resolve) { setTimeout(resolve, 500); });
                } finally {
                    clearTimeout(timer);
                }
            }
            const timedOut = lastRequestError && lastRequestError.name === 'AbortError';
            return { data: null, error: { message: timedOut
                ? 'Supabase не ответил за ' + Math.round(timeoutMs / 1000) + ' секунд (' + method + '). Изменения не подтверждены; перед повторным сохранением проверьте, не появилась ли запись.'
                : ((lastRequestError && lastRequestError.message) ? String(lastRequestError.message) : 'Сетевая ошибка при обращении к Supabase.') } };
        }
"""
s=s[:start]+new+s[end:]
oldtimeout="""            async function saveWithTimeout(p) {
                return await withDbTimeout(saveMatchPayload(p), 38000,
                    { data: null, error: { message: 'Сохранение не завершилось за 38 секунд. Запросы к Supabase теперь имеют собственный таймаут и повтор для безопасных операций. Проверьте соединение и попробуйте ещё раз.' } });
            }"""
newtimeout="""            async function saveWithTimeout(p) {
                return await withDbTimeout(saveMatchPayload(p), 125000,
                    { data: null, error: { message: 'Сохранение не завершилось за 125 секунд. Не нажимайте «Сохранить» повторно сразу: сначала проверьте, не применились ли изменения.' } });
            }"""
assert oldtimeout in s
s=s.replace(oldtimeout,newtimeout,1)
p.write_text(s,encoding="utf-8")
print("Extended Supabase write timeout to 60s and outer save wait to 125s; timeout covers response body")
