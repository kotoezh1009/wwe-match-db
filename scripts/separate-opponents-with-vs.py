from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""            const right = getParticipantValues('right');
            if (!left.length || !right.length) {
                throw new Error('Заполните участников слева и справа.');
            }
            return left.join(' & ') + ' vs ' + right.join(' & ');"""
new="""            const right = getParticipantValues('right');
            if (!left.length || !right.length) {
                throw new Error('Заполните участников слева и справа.');
            }
            // Левая сторона может быть командой, каждый участник справа — отдельный соперник.
            return left.join(' & ') + ' vs ' + right.join(' vs ');"""
assert s.count(old)==1
s=s.replace(old,new,1)
old="""                const rightSide = sides.slice(1).join(' vs ');
                leftNames = wrestlerNamesFromSide(leftSide).map(function (p) { return p.name; });
                rightNames = wrestlerNamesFromSide(rightSide).map(function (p) { return p.name; });"""
new="""                leftNames = wrestlerNamesFromSide(leftSide).map(function (p) { return p.name; });
                rightNames = [];
                sides.slice(1).forEach(function (opponent) {
                    wrestlerNamesFromSide(opponent).forEach(function (p) { rightNames.push(p.name); });
                });"""
assert s.count(old)==1
s=s.replace(old,new,1)
old="""                                    <button type="button" class="btn btn-sm participants-add-btn" data-add-side="right">+ Участник</button>"""
new="""                                    <button type="button" class="btn btn-sm participants-add-btn" data-add-side="right">+ Добавить противника</button>"""
assert s.count(old)==1
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Right-side participants now serialize as separate vs opponents; update edit parsing and button label")
