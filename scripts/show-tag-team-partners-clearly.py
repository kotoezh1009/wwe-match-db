from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""        function applyParticipantSlotsForMatchType(type) {
            const counts = participantSlotsForMatchType(type);
            [['left', counts[0]], ['right', counts[1]]].forEach(function (entry) {"""
new="""        function applyParticipantSlotsForMatchType(type) {
            const counts = participantSlotsForMatchType(type);
            const isTagTeam = /^tag team \\d+ vs \\d+$/i.test(String(type || '').trim());
            const editor = document.querySelector('.participants-editor');
            if (editor) editor.classList.toggle('is-tag-team', isTagTeam);
            const sideTitles = document.querySelectorAll('.participants-side-title');
            if (sideTitles.length >= 2) {
                sideTitles[0].textContent = isTagTeam ? 'Команда 1' : 'Слева';
                sideTitles[1].textContent = isTagTeam ? 'Команда 2' : 'Справа';
            }
            document.querySelectorAll('.participants-add-btn').forEach(function (button) {
                button.textContent = isTagTeam ? '+ Добавить напарника' : '+ Добавить противника';
            });
            [['left', counts[0]], ['right', counts[1]]].forEach(function (entry) {"""
assert s.count(old)==1
s=s.replace(old,new,1)
css="""
        .participants-editor.is-tag-team #participantsLeftList .participant-row + .participant-row,
        .participants-editor.is-tag-team #participantsRightList .participant-row + .participant-row {
            margin-top: 8px;
        }
        .participants-editor.is-tag-team #participantsLeftList .participant-row + .participant-row::before,
        .participants-editor.is-tag-team #participantsRightList .participant-row + .participant-row::before {
            content: none;
            display: none;
        }
        .participants-editor.is-tag-team .participants-side-title {
            color: var(--red-primary);
        }
"""
anchor="""        .participant-field {
            position: relative;"""
assert s.count(anchor)==1
s=s.replace(anchor,css+"\n"+anchor,1)
p.write_text(s,encoding="utf-8")
print("For tag-team formats, label sides as teams, remove internal vs separators, and relabel add buttons as partners")
