from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
anchor="        let showEditionModalState = null;"
assert s.count(anchor)==1
s=s.replace(anchor,anchor+"\n        let showEditionEditMode = false;",1)
# Ensure auth transition rerenders show catalog once admin status changes
needle="""            if (wasAdmin !== isAdmin && currentMatchId && currentDetailMatch) {
                loadSingleMatch(currentMatchId);
            }"""
replacement="""            if (wasAdmin !== isAdmin && currentMatchId && currentDetailMatch) {
                loadSingleMatch(currentMatchId);
            }
            if (wasAdmin !== isAdmin && currentView === 'shows') {
                if (isAdmin) bindShowEditionButtons();
                renderShowsPage();
            }"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
# visible edit toggle next to back link
needle="""                    (isAdmin ? '<button type="button" class="btn btn-primary" data-add-show-edition="1" data-promo="' + escapeHtml(promo.id) + '" data-family="' + escapeHtml(famKey) + '">+ Добавить выпуск</button>' : '') +
                    '<a class="home-more-link" href="' + backHref + '">\\u2190 Назад к списку PLE</a></div>' +"""
replacement="""                    (isAdmin ? '<button type="button" class="btn" data-toggle-show-edition-edit="1">' + (showEditionEditMode ? 'Готово' : 'Редактировать') + '</button><button type="button" class="btn btn-primary" data-add-show-edition="1" data-promo="' + escapeHtml(promo.id) + '" data-family="' + escapeHtml(famKey) + '">+ Добавить выпуск</button>' : '') +
                    '<a class="home-more-link" href="' + backHref + '">\\u2190 Назад к списку PLE</a></div>' +"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
# event handler toggle and add event handling even after initial binding
needle="""            document.addEventListener('click', function (e) {
                const add = e.target && e.target.closest ? e.target.closest('[data-add-show-edition]') : null;"""
replacement="""            document.addEventListener('click', function (e) {
                const toggle = e.target && e.target.closest ? e.target.closest('[data-toggle-show-edition-edit]') : null;
                if (toggle) {
                    e.preventDefault(); e.stopPropagation();
                    showEditionEditMode = !showEditionEditMode;
                    renderShowsPage();
                    return;
                }
                const add = e.target && e.target.closest ? e.target.closest('[data-add-show-edition]') : null;"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
# CSS make rename controls visible in edit mode
needle="""                    const editShowBtn = isAdmin ? '<button type="button" class="show-edit-btn" data-edit-show="' + escapeHtml(name) + '" title="Оценить шоу (Cagematch)">★</button><button type="button" class="show-edit-btn" style="right:38px" data-rename-show-edition="' + escapeHtml(name) + '" data-promo="' + escapeHtml(promo.id) + '" data-family="' + escapeHtml(famKey) + '" title="Изменить название выпуска">✎</button>' : '';"""
replacement="""                    const editShowBtn = isAdmin ? '<button type="button" class="show-edit-btn" data-edit-show="' + escapeHtml(name) + '" title="Оценить шоу (Cagematch)">★</button><button type="button" class="show-edit-btn ' + (showEditionEditMode ? 'show-edit-btn--visible' : '') + '" style="right:38px" data-rename-show-edition="' + escapeHtml(name) + '" data-promo="' + escapeHtml(promo.id) + '" data-family="' + escapeHtml(famKey) + '" title="Изменить название выпуска">✎</button>' : '';"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
# add visible class CSS rule
needle="""            styleEl.textContent = '.show-card--edition{position:relative}.show-edit-btn{"""
replacement="""            styleEl.textContent = '.show-card--edition{position:relative}.show-edit-btn--visible{opacity:1;pointer-events:auto}.show-edit-btn{"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
p.write_text(s,encoding="utf-8")
print("Added explicit edit-mode control and auth refresh")
