from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""                    (isAdmin ? '<button type="button" class="btn" data-toggle-show-edition-edit="1">' + (showEditionEditMode ? 'Готово' : 'Редактировать') + '</button><button type="button" class="btn btn-primary" data-add-show-edition="1" data-promo="' + escapeHtml(promo.id) + '" data-family="' + escapeHtml(famKey) + '">+ Добавить выпуск</button>' : '') +
                    '<a class="home-more-link" href="' + backHref + '">\\u2190 Назад к списку PLE</a></div>' +"""
new="""                    (isAdmin ? '<button type="button" class="btn btn-primary" data-add-show-edition="1" data-promo="' + escapeHtml(promo.id) + '" data-family="' + escapeHtml(famKey) + '">+ Добавить выпуск</button><button type="button" class="btn" data-toggle-show-edition-edit="1">' + (showEditionEditMode ? 'Готово' : 'Редактировать') + '</button>' : '') +
                    '<a class="home-more-link" href="' + backHref + '">\\u2190 Назад к списку PLE</a></div>' +"""
assert s.count(old)==1
p.write_text(s.replace(old,new,1),encoding="utf-8")
print("Moved edit button after add edition button")
