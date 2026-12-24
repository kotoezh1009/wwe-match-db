from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old='<input id="f_match_type" type="text" class="input">'
new='''<select id="f_match_type" class="input">
                                <option value="One-on-One">One-on-One</option>
                                <option value="Triple Threat">Triple Threat</option>
                                <option value="Fatal Four-Way">Fatal Four-Way</option>
                                <option value="Five-Way Match">Five-Way Match</option>
                                <option value="Six-Person Match">Six-Person Match</option>
                                <option value="Seven-Person Match">Seven-Person Match</option>
                                <option value="Eight-Person Match">Eight-Person Match</option>
                                <option value="Tag Team 2 vs 2">Tag Team 2 vs 2</option>
                                <option value="Tag Team 3 vs 3">Tag Team 3 vs 3</option>
                                <option value="Tag Team 4 vs 4">Tag Team 4 vs 4</option>
                                <option value="Tag Team 5 vs 5">Tag Team 5 vs 5</option>
                                <option value="Tag Team 6 vs 6">Tag Team 6 vs 6</option>
                                <option value="Battle Royal">Battle Royal</option>
                                <option value="Royal Rumble">Royal Rumble</option>
                            </select>'''
assert s.count(old)==1
s=s.replace(old,new,1)
needle="""        function setParticipantFormValues(match) {"""
helper="""        function participantSlotsForMatchType(type) {
            const value = String(type || 'One-on-One').trim().toLowerCase();
            const tag = value.match(/^tag team (\\\\d+) vs (\\\\d+)$/i);
            if (tag) return [Number(tag[1]), Number(tag[2])];
            if (value === 'triple threat') return [1, 2];
            if (value === 'fatal four-way') return [1, 3];
            if (value === 'five-way match') return [1, 4];
            if (value === 'six-person match') return [3, 3];
            if (value === 'seven-person match') return [3, 4];
            if (value === 'eight-person match') return [4, 4];
            // Battle Royal / Royal Rumble: start with two sides; admin can add the remaining entrants.
            return [1, 1];
        }

        function applyParticipantSlotsForMatchType(type) {
            const counts = participantSlotsForMatchType(type);
            [['left', counts[0]], ['right', counts[1]]].forEach(function (entry) {
                const side = entry[0], required = entry[1];
                const list = document.getElementById(side === 'left' ? 'participantsLeftList' : 'participantsRightList');
                if (!list) return;
                while (list.querySelectorAll('.participant-input').length < required) addParticipantRow(side, '');
                while (list.querySelectorAll('.participant-input').length > required) {
                    const rows = list.querySelectorAll('.participant-row');
                    if (rows.length <= required) break;
                    rows[rows.length - 1].remove();
                }
            });
            updateParticipantsHidden();
        }

"""
assert s.count(needle)==1
s=s.replace(needle,helper+needle,1)
old="""            document.getElementById('f_match_type').value = (match ? match.match_type : '') || '';
            document.getElementById('f_championship').value"""
new="""            const matchTypeSelect = document.getElementById('f_match_type');
            const savedMatchType = (match ? match.match_type : '') || 'One-on-One';
            if (savedMatchType && !Array.from(matchTypeSelect.options).some(function (option) { return option.value === savedMatchType; })) {
                const customOption = document.createElement('option');
                customOption.value = savedMatchType;
                customOption.textContent = savedMatchType;
                matchTypeSelect.appendChild(customOption);
            }
            matchTypeSelect.value = savedMatchType;
            applyParticipantSlotsForMatchType(savedMatchType);
            document.getElementById('f_championship').value"""
assert s.count(old)==1
s=s.replace(old,new,1)
needle="""            document.querySelectorAll('.participants-add-btn').forEach(function (btn) {"""
bind="""            document.getElementById('f_match_type').addEventListener('change', function () {
                applyParticipantSlotsForMatchType(this.value);
            });
"""
assert s.count(needle)==1
s=s.replace(needle,bind+needle,1)
p.write_text(s,encoding="utf-8")
print("Replace match type text field with supplied choices and dynamically size participant slots for selected format")
