from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""                    (isAdmin ? '<button type="button" class="btn btn-primary" data-add-show-edition="1" data-promo="' + escapeHtml(promo.id) + '" data-family="' + escapeHtml(famKey) + '">+ Добавить выпуск</button><button type="button" class="btn" data-toggle-show-edition-edit="1">' + (showEditionEditMode ? 'Готово' : 'Редактировать') + '</button>' : '') +
                    '<a class="home-more-link" href="' + backHref + '">\\u2190 Назад к списку PLE</a></div>' +"""
new="""                    (isAdmin ? '<span class="show-edition-header-actions"><button type="button" class="btn btn-primary" data-add-show-edition="1" data-promo="' + escapeHtml(promo.id) + '" data-family="' + escapeHtml(famKey) + '">+ Добавить выпуск</button><button type="button" class="btn" data-toggle-show-edition-edit="1">' + (showEditionEditMode ? 'Готово' : 'Редактировать') + '</button></span>' : '') +
                    '<a class="home-more-link" href="' + backHref + '">\\u2190 Назад к списку PLE</a></div>' +"""
assert s.count(old)==1
s=s.replace(old,new,1)
needle="        function renderShowsPage() {"
css="""        (function addShowEditionHeaderSpacingStyle() {
            const style = document.createElement('style');
            style.textContent = '.show-edition-header-actions{display:inline-flex;align-items:center;gap:6px;flex-wrap:wrap}.home-section-head{column-gap:12px}';
            document.head.appendChild(style);
        })();

"""
assert s.count(needle)==1
s=s.replace(needle,css+needle,1)
p.write_text(s,encoding="utf-8")
print("Grouped show edition controls with 6px spacing")
