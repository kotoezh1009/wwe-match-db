from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""        function bindShowEditionButtons() {
            if (!isAdmin || document.body.dataset.showEditionEvents === '1') return;
            document.body.dataset.showEditionEvents = '1';
            document.addEventListener('click', function (e) {
                const toggle = e.target && e.target.closest ? e.target.closest('[data-toggle-show-edition-edit]') : null;
                if (toggle) {
                    e.preventDefault(); e.stopPropagation();
                    showEditionEditMode = !showEditionEditMode;
                    renderShowsPage();
                    return;
                }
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
        }"""
new="""        function bindShowEditionButtons() {
            if (document.body.dataset.showEditionEvents === '1') return;
            document.body.dataset.showEditionEvents = '1';
            document.addEventListener('click', function (e) {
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
            }, true);
        }"""
assert s.count(old)==1, "Could not locate current delegated handler"
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Switch show edition actions to capture-phase click delegation")
