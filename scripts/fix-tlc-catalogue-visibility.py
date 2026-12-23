from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="""                'royal rumble', 'wrestlemania', 'summer slam', 'summerslam',
                'survivor series', 'money in the bank', 'elimination chamber',"""
new="""                'royal rumble', 'wrestlemania', 'summer slam', 'summerslam',
                'tlc: tables, ladders & chairs ... and stairs', 'tables, ladders & chairs',
                'survivor series', 'money in the bank', 'elimination chamber',"""
assert s.count(old)==1
s=s.replace(old,new,1)
old="""            if (promo.id === 'wwe' && (!year || year === '2023')) {
                ownedShows['Night of Champions 2023'] = { name: 'Night of Champions 2023', count: 0, lastDate: '2023-05-27' };
            }"""
new=old+"""
            if (promo.id === 'wwe' && (!year || (Number(year) >= 2009 && Number(year) <= 2020))) {
                [
                    ['TLC 2020', '2020-12-20'], ['TLC 2019', '2019-12-15'],
                    ['TLC 2018', '2018-12-16'], ['TLC 2017', '2017-10-22'],
                    ['TLC 2016', '2016-12-04'],
                    ['TLC: Tables, Ladders & Chairs ... And Stairs 2014', '2014-12-14'],
                    ['TLC 2013', '2013-12-15'], ['TLC 2012', '2012-12-16'],
                    ['TLC 2011', '2011-12-18'], ['TLC 2010', '2010-12-19'],
                    ['TLC 2009', '2009-12-13']
                ].forEach(function (item) {
                    if (!year || String(item[1]).slice(0, 4) === String(year)) {
                        ownedShows[item[0]] = ownedShows[item[0]] || { name: item[0], count: 0, lastDate: item[1] };
                    }
                });
            }"""
assert s.count(old)==1
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Recognize TLC PLE names and inject editions into WWE series catalogue")
