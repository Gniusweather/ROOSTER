#!/usr/bin/env python3
from pathlib import Path

html = Path('index.html').read_text()

# Fix the variable shadowing: hrs += hrs(...) -> mHrs += hrs(...)
old = "(store[m]||[]).forEach(r=>{ hrs += hrs(r.gma2); });"
new = "(store[m]||[]).forEach(r=>{ mHrs += hrs(r.gma2); });"
if old in html:
    html = html.replace(old, new, 1)
    print('fixed shadowing')
else:
    print('pattern not found')
    i = html.find('calc2026Yearly')
    print(html[i:i+400])

# Also fix the variable declaration
old2 = "let hrs=0;"
new2 = "let mHrs=0;"
# Only in calc2026Yearly
i = html.find('function calc2026Yearly')
j = html.find('function render2026')
section = html[i:j]
if 'let hrs=0;' in section:
    section = section.replace('let hrs=0;', 'let mHrs=0;', 1)
    section = section.replace('monthly[m] = hrs;', 'monthly[m] = mHrs;', 1)
    section = section.replace('totalHrs += hrs;', 'totalHrs += mHrs;', 1)
    html = html[:i] + section + html[j:]
    print('fixed declarations')

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v29'" in sw:
    sw = sw.replace("'rooster-v29'", "'rooster-v30'")
    Path('sw.js').write_text(sw)
    print('sw -> v30')

Path('index.html').write_text(html)
print('ok')
