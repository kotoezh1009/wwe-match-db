from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
# Add 2015 to the synthetic WWE TLC editions in the PLE catalogue.
needle="""                    ['TLC 2016', '2016-12-04'],
                    ['TLC: Tables, Ladders & Chairs ... And Stairs 2014', '2014-12-14'],"""
replacement="""                    ['TLC 2016', '2016-12-04'], ['TLC 2015', '2015-12-13'],
                    ['TLC: Tables, Ladders & Chairs ... And Stairs 2014', '2014-12-14'],"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
# Add ratings where Cagematch event totals were verified; 2015 rating separately.
needle="""            'night of champions 2026': 6.35,"""
replacement="""            'tlc 2009': 5.45, 'tlc 2010': 7.20, 'tlc 2011': 6.42,
            'tlc 2014': 3.55, 'tlc: tables, ladders & chairs ... and stairs 2014': 3.55,
            'tlc 2015': 6.58, 'tlc 2016': 7.12, 'tlc 2017': 6.18,
            'tlc 2018': 6.63, 'tlc 2019': 4.23, 'tlc 2020': 8.18,
            'night of champions 2026': 6.35,"""
assert s.count(needle)==1
s=s.replace(needle,replacement,1)
# Add TLC logo aliases.
needle="""        const SHOW_LOGOS = {"""
assert s.count(needle)==1
s=s.replace(needle,needle+"""
            'tlc': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2009': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2010': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2011': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2012': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2013': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2014': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc: tables, ladders & chairs ... and stairs 2014': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2015': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2016': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2017': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2018': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2019': 'assets/wrestlers/wwe-tlc-logo.png',
            'tlc 2020': 'assets/wrestlers/wwe-tlc-logo.png',""",1)
p.write_text(s,encoding="utf-8")
print("Added TLC 2015, verified event ratings, and logo aliases")
