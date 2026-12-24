from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old=r"const tag = value.match(/^tag team (\\d+) vs (\\d+)$/i);"
new=r"const tag = value.match(/^tag team (\d+) vs (\d+)$/i);"
assert s.count(old)==1, "Could not locate escaped tag-team matcher"
s=s.replace(old,new,1)
type_block="""                        <div class="form-group">
                            <label class="form-label" for="f_match_type">Тип матча</label>
                            <select id="f_match_type" class="input">"""
start=s.index(type_block)
end=s.index("""                        </div>""", start)+len("""                        </div>""")
block=s[start:end]
s=s[:start]+s[end:]
show_end="""                        <div class="form-group">
                            <label class="form-label" for="f_show_name">Шоу *</label>
                            <input id="f_show_name" type="text" class="input" placeholder="Например: RAW" required>
                        </div>"""
assert s.count(show_end)==1
s=s.replace(show_end,show_end+"\n\n"+block,1)
p.write_text(s,encoding="utf-8")
print("Fix numeric tag-team type matcher and move match type selector beside show field")
