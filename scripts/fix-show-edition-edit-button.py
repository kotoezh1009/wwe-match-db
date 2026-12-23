from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""            document.addEventListener('click', function (e) {
                const target = e.target && e.target.closest ? e.target.closest('[data-toggle-show-edition-edit], [data-add-show-edition], [data-rename-show-edition]') : null;
                if (!target) return;
                e.preventDefault();
                e.stopPropagation();
                if (typeof e.stopImmediatePropagation === 'function') e.stopImmediatePropagation();
                if (!isAdmin) { showToast('Войдите под учётной записью администратора.'); return; }
                if (target.hasAttribute('data-toggle-show-edition-edit')) {
                    showEditionEditMode = !showEditionEditMode;
                    renderShowsPage();
                } else if (target.hasAttribute('data-add-show-edition')) {
                    openShowEditionEditor('add', target.dataset.promo, target.dataset.family, '');
                } else {
                    openShowEditionEditor('edit', target.dataset.promo, target.dataset.family, target.dataset.renameShowEdition);
                }
            }, true);"""
new="""            document.addEventListener('click', function (e) {
                const target = e.target && e.target.closest ? e.target.closest('[data-toggle-show-edition-edit], [data-add-show-edition], [data-rename-show-edition]') : null;
                if (!target) return;
                // Button-level handlers perform the action. This fallback only blocks navigation
                // if the button is nested inside an anchor.
                if (target.tagName === 'BUTTON') { e.preventDefault(); e.stopPropagation(); }
            });"""
assert s.count(old)==1
s=s.replace(old,new,1)
needle="""                    (editionCards ? '<div class="shows-grid">' + editionCards + '</div>' : '<div class="empty-state">Выпуски пока не добавлены.</div>');
                return;"""
replacement="""                    (editionCards ? '<div class="shows-grid">' + editionCards + '</div>' : '<div class="empty-state">Выпуски пока не добавлены.</div>');
                // Bind actions directly to freshly rendered buttons; avoid nested-anchor click interception.
                wrap.querySelectorAll('[data-toggle-show-edition-edit]').forEach(function (btn) {
                    btn.addEventListener('click', function (e) {
                        e.preventDefault(); e.stopPropagation();
                        if (!isAdmin) { showToast('Войдите под учётной записью администратора.'); return; }
                        showEditionEditMode = !showEditionEditMode;
                        renderShowsPage();
                    });
                });
                wrap.querySelectorAll('[data-add-show-edition]').forEach(function (btn) {
                    btn.addEventListener('click', function (e) {
                        e.preventDefault(); e.stopPropagation();
                        if (!isAdmin) { showToast('Войдите под учётной записью администратора.'); return; }
                        openShowEditionEditor('add', btn.dataset.promo, btn.dataset.family, '');
                    });
                });
                wrap.querySelectorAll('[data-rename-show-edition]').forEach(function (btn) {
                    btn.addEventListener('click', function (e) {
                        e.preventDefault(); e.stopPropagation();
                        if (!isAdmin) { showToast('Войдите под учётной записью администратора.'); return; }
                        openShowEditionEditor('edit', btn.dataset.promo, btn.dataset.family, btn.dataset.renameShowEdition);
                    });
                });
                return;"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
p.write_text(s,encoding="utf-8")
print("Attach click handlers directly to show edition controls after rendering")
