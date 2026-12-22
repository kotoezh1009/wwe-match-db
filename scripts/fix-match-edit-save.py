from pathlib import Path
p = Path("index.html")
s = p.read_text(encoding="utf-8")
old = """        async function handleMatchFormSubmit(e) {
            e.preventDefault();
            if (!isAdmin) return;

            let payload;"""
new = """        async function handleMatchFormSubmit(e) {
            e.preventDefault();
            if (!isAdmin) {
                showToast('Сохранение недоступно: войдите в аккаунт администратора и откройте редактирование заново.');
                return;
            }
            if (!supabaseClient) {
                showToast('Не удалось подключиться к базе данных. Обновите страницу и войдите в аккаунт администратора снова.');
                return;
            }

            let payload;"""
assert s.count(old) == 1, "Не найдено единственное начало обработчика сохранения"
s = s.replace(old, new, 1)
old2 = """                const retryResult = await saveWithTimeout(fallbackPayload);
                error = retryResult.error;
                criteriaFallbackUsed = !error;"""
new2 = """                try {
                    const retryResult = await saveWithTimeout(fallbackPayload);
                    error = retryResult.error;
                    criteriaFallbackUsed = !error;
                } catch (retryErr) {
                    error = { message: (retryErr && retryErr.message) ? retryErr.message : String(retryErr) };
                }"""
assert s.count(old2) == 1, "Не найден блок повторного сохранения"
s = s.replace(old2, new2, 1)
# Ensure unexpected errors during the save flow cannot leave the button permanently disabled.
old3 = """            const saveBtn = document.getElementById('matchSaveBtn');
            saveBtn.disabled = true;"""
new3 = """            const saveBtn = document.getElementById('matchSaveBtn');
            if (!saveBtn) {
                showToast('Не найдена кнопка сохранения. Закройте форму и откройте её заново.');
                return;
            }
            saveBtn.disabled = true;"""
assert s.count(old3) == 1, "Не найдено место блокировки кнопки"
s = s.replace(old3, new3, 1)
p.write_text(s, encoding="utf-8")
print("Патч сохранения применён")
