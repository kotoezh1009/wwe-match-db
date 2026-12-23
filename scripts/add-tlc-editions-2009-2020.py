from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
needle="""                if (famKey === pleFamilyKey('Night of Champions') && (!famYear || famYear === '2023')) {
                    editionDates['Night of Champions 2023'] = { first: '2023-05-27', last: '2023-05-27', count: 0 };
                }"""
insert=needle+"""
                if (famKey === pleFamilyKey('TLC') || famKey === pleFamilyKey('Tables, Ladders & Chairs')) {
                    [
                        ['TLC 2020', '2020-12-20'],
                        ['TLC 2019', '2019-12-15'],
                        ['TLC 2018', '2018-12-16'],
                        ['TLC 2017', '2017-10-22'],
                        ['TLC 2016', '2016-12-04'],
                        ['TLC: Tables, Ladders & Chairs ... And Stairs 2014', '2014-12-14'],
                        ['TLC 2013', '2013-12-15'],
                        ['TLC 2012', '2012-12-16'],
                        ['TLC 2011', '2011-12-18'],
                        ['TLC 2010', '2010-12-19'],
                        ['TLC 2009', '2009-12-13']
                    ].forEach(function (item) {
                        if (!editionDates[item[0]]) editionDates[item[0]] = { first: item[1], last: item[1], count: 0 };
                    });
                }"""
assert s.count(needle)==1
s=s.replace(needle,insert,1)
p.write_text(s,encoding="utf-8")
print("Added TLC editions 2009-2020 to the series catalogue")
