from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
anchor="        let showRatingEditingName = null;"
addition=r"""
        // Дополнительные выпуски и отображаемые названия серий хранятся в общей БД.
        let showEditionsCache = [];
        let showEditionsLoaded = false;
        let showEditionModalState = null;
        async function loadShowEditionsFromDb() {
            if (showEditionsLoaded || !supabaseClient) return;
            try {
                const r = await supabaseClient.from('show_editions').select('id,promotion_id,family_key,source_show_name,display_name,event_date');
                if (r && !r.error && Array.isArray(r.data)) showEditionsCache = r.data;
            } catch (_) {}
            showEditionsLoaded = true;
        }
        function showEditionOverride(promoId, familyKey, sourceName) {
            return showEditionsCache.find(function (x) {
                return x.promotion_id === promoId && x.family_key === familyKey && x.source_show_name === sourceName;
            }) || null;
        }
        function openShowEditionEditor(mode, promoId, familyName, sourceName) {
            if (!isAdmin) return;
            const familyKey = pleFamilyKey(familyName);
            const current = sourceName ? showEditionOverride(promoId, familyKey, sourceName) : null;
            const defaultDate = current && current.event_date ? current.event_date : '';
            const defaultName = current && current.display_name ? current.display_name : (sourceName || '');
            const name = window.prompt(mode === 'add' ? 'Название нового выпуска:' : 'Новое название выпуска:', defaultName);
            if (name === null) return;
            const cleanName = name.trim();
            if (!cleanName) { showToast('Название не может быть пустым'); return; }
            const date = window.prompt('Дата выпуска (ГГГГ-ММ-ДД). Можно оставить пустой:', defaultDate);
            if (date === null) return;
            if (date.trim() && !/^\d{4}-\d{2}-\d{2}$/.test(date.trim())) { showToast('Укажите дату в формате ГГГГ-ММ-ДД'); return; }
            saveShowEdition(promoId, familyKey, mode === 'add' ? cleanName : sourceName, cleanName, date.trim());
        }
        async function saveShowEdition(promoId, familyKey, sourceName, displayName, eventDate) {
            if (!isAdmin || !supabaseClient) { showToast('Нет подключения или прав администратора'); return; }
            const existing = showEditionOverride(promoId, familyKey, sourceName);
            const payload = {
                promotion_id: promoId, family_key: familyKey, source_show_name: sourceName,
                display_name: displayName, event_date: eventDate || null
            };
            try {
                const result = await supabaseClient.from('show_editions').upsert(payload, { onConflict: 'promotion_id,family_key,source_show_name' }).select('id,promotion_id,family_key,source_show_name,display_name,event_date');
                if (!result || result.error) { showToast('Не удалось сохранить выпуск: ' + ((result && result.error && result.error.message) || 'ошибка базы')); return; }
                showEditionsCache = showEditionsCache.filter(function (x) {
                    return !(x.promotion_id === promoId && x.family_key === familyKey && x.source_show_name === sourceName);
                });
                if (result.data && result.data[0]) showEditionsCache.push(result.data[0]);
                else showEditionsCache.push(Object.assign({ id: existing && existing.id }, payload));
                showToast('Выпуск сохранён');
                renderShowsPage();
            } catch (e) { showToast('Ошибка сохранения выпуска: ' + (e.message || e)); }
        }
        function bindShowEditionButtons() {
            if (!isAdmin || document.body.dataset.showEditionEvents === '1') return;
            document.body.dataset.showEditionEvents = '1';
            document.addEventListener('click', function (e) {
                const add = e.target && e.target.closest ? e.target.closest('[data-add-show-edition]') : null;
                if (add) {
                    e.preventDefault(); e.stopPropagation();
                    openShowEditionEditor('add', add.dataset.promo, add.dataset.family, '');
                    return;
                }
                const edit = e.target && e.target.closest ? e.target.closest('[data-rename-show-edition]') : null;
                if (edit) {
                    e.preventDefault(); e.stopPropagation();
                    openShowEditionEditor('edit', edit.dataset.promo, edit.dataset.family, edit.dataset.renameShowEdition);
                }
            });
        }
"""
assert s.count(anchor)==1
s=s.replace(anchor, addition+"\n"+anchor,1)
# Render: trigger async load and event binding before handling family view
needle="            const familyParam = String(urlParams.get('family') || '').trim();"
replacement="""            if (!showEditionsLoaded && supabaseClient) {
                loadShowEditionsFromDb().then(function () { renderShowsPage(); });
            }
            bindShowEditionButtons();
            const familyParam = String(urlParams.get('family') || '').trim();"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
# Add metadata-only editions to the family view and render aliases
needle="""                if (famKey === pleFamilyKey('Night of Champions') && (!famYear || famYear === '2023')) {
                    editionDates['Night of Champions 2023'] = { first: '2023-05-27', last: '2023-05-27', count: 0 };
                }
                const editions = Object.keys(editionDates).sort(function (a, b) {"""
replacement="""                if (famKey === pleFamilyKey('Night of Champions') && (!famYear || famYear === '2023')) {
                    editionDates['Night of Champions 2023'] = { first: '2023-05-27', last: '2023-05-27', count: 0 };
                }
                showEditionsCache.filter(function (x) { return x.promotion_id === promo.id && x.family_key === famKey; }).forEach(function (x) {
                    if (!editionDates[x.source_show_name]) editionDates[x.source_show_name] = { first: x.event_date || '', last: x.event_date || '', count: 0 };
                    else if (x.event_date) { editionDates[x.source_show_name].first = x.event_date; editionDates[x.source_show_name].last = x.event_date; }
                });
                const editions = Object.keys(editionDates).sort(function (a, b) {"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
needle="""                    const rec = editionDates[name];
                    const dateText = rec.first && rec.last && rec.first !== rec.last
                        ? formatDateRu(rec.first) + ' \\u2014 ' + formatDateRu(rec.last)
                        : formatDateRu(rec.first || rec.last);
                    const famName = pleFamilyName(name);
                    const logoName = SHOW_LOGOS[String(name || '').trim().toLowerCase()] ? name : famName;
                    const hasLogo = Boolean(SHOW_LOGOS[String(logoName || '').trim().toLowerCase()]);
                    const editShowBtn = isAdmin ? '<button type="button" class="show-edit-btn" data-edit-show="' + escapeHtml(name) + '" title="Оценить шоу (Cagematch)">✎</button>' : '';
                    return '<a class="show-card show-card--edition" href="index.html?view=list&show=' + encodeURIComponent(name) + '">' + editShowBtn +
                        (hasLogo ? '<div class="show-card-logo">' + showLogoHtml(logoName) + '</div>' : '<div class="show-card-name">' + escapeHtml(name) + '</div>') +
                        (dateText ? '<div class="show-card-meta">' + escapeHtml(dateText) + '</div>' : '') +
                        '<div class="show-card-meta">матчей в базе: ' + rec.count + showRatingsPillsHtml(name) + '</div></a>';"""
replacement="""                    const rec = editionDates[name];
                    const meta = showEditionOverride(promo.id, famKey, name);
                    const displayName = meta && meta.display_name ? meta.display_name : name;
                    const dateValue = meta && meta.event_date ? meta.event_date : (rec.first || rec.last);
                    const dateText = dateValue ? formatDateRu(dateValue) : '';
                    const famName = pleFamilyName(displayName);
                    const logoName = SHOW_LOGOS[String(displayName || '').trim().toLowerCase()] ? displayName : famName;
                    const hasLogo = Boolean(SHOW_LOGOS[String(logoName || '').trim().toLowerCase()]);
                    const editShowBtn = isAdmin ? '<button type="button" class="show-edit-btn" data-edit-show="' + escapeHtml(name) + '" title="Оценить шоу (Cagematch)">★</button><button type="button" class="show-edit-btn" style="right:38px" data-rename-show-edition="' + escapeHtml(name) + '" data-promo="' + escapeHtml(promo.id) + '" data-family="' + escapeHtml(famKey) + '" title="Изменить название выпуска">✎</button>' : '';
                    return '<a class="show-card show-card--edition" href="index.html?view=list&show=' + encodeURIComponent(name) + '">' + editShowBtn +
                        (hasLogo ? '<div class="show-card-logo">' + showLogoHtml(logoName) + '</div>' : '<div class="show-card-name">' + escapeHtml(displayName) + '</div>') +
                        (dateText ? '<div class="show-card-meta">' + escapeHtml(dateText) + '</div>' : '') +
                        '<div class="show-card-meta">матчей в базе: ' + rec.count + showRatingsPillsHtml(name) + '</div></a>';"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
needle="""                wrap.innerHTML =
                    '<div class="home-section-head"><h3>' + escapeHtml(pleFamilyDisplay(familyParam)) + '</h3>' +
                    '<a class="home-more-link" href="' + backHref + '">\\u2190 Назад к списку PLE</a></div>' +"""
replacement="""                wrap.innerHTML =
                    '<div class="home-section-head"><h3>' + escapeHtml(pleFamilyDisplay(familyParam)) + '</h3>' +
                    (isAdmin ? '<button type="button" class="btn btn-primary" data-add-show-edition="1" data-promo="' + escapeHtml(promo.id) + '" data-family="' + escapeHtml(famKey) + '">+ Добавить выпуск</button>' : '') +
                    '<a class="home-more-link" href="' + backHref + '">\\u2190 Назад к списку PLE</a></div>' +"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
p.write_text(s,encoding="utf-8")
print("Patched show edition management UI")

# Retry patch after concurrent repository automation completed.
