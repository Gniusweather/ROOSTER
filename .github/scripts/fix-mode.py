#!/usr/bin/env python3
from pathlib import Path

html = Path('index.html').read_text()

# Fix 1: store loading uses mode before declaration
old1 = "const src = (mode==='2027' && typeof PRESET2027!=='undefined' && PRESET2027[m]) ? PRESET2027[m] : (PRESET[m]||null);"
new1 = "const src = (typeof PRESET2027!=='undefined' && PRESET2027[m] && window._year==='2027') ? PRESET2027[m] : (PRESET[m]||null);"
if old1 in html:
    html = html.replace(old1, new1, 1)
    print('fixed store')
else:
    print('store pattern not found')

# Fix 2: set window._year in init
old2 = "mode = '2026';\ncurrent = MONTHS[_today.getMonth()];"
new2 = "mode = '2026';\nwindow._year = '2026';\ncurrent = MONTHS[_today.getMonth()];"
if old2 in html:
    html = html.replace(old2, new2, 1)
    print('fixed init')
else:
    print('init pattern not found')

# Fix 3: 2027 tab click
old3 = "b27.onclick=()=>{ mode='2027'; current='January'; render(); };"
new3 = "b27.onclick=()=>{ mode='2027'; window._year='2027'; current='January'; render(); };"
if old3 in html:
    html = html.replace(old3, new3, 1)
    print('fixed 2027 click')

# Fix 4: 2026 tab clicks
old4 = "b.onclick=()=>{ mode='2026'; current=m; render(); };"
new4 = "b.onclick=()=>{ mode='2026'; window._year='2026'; current=m; render(); };"
if old4 in html:
    html = html.replace(old4, new4, 1)
    print('fixed 2026 click')

Path('index.html').write_text(html)

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v22'" in sw:
    sw = sw.replace("'rooster-v22'", "'rooster-v23'")
    Path('sw.js').write_text(sw)
    print('sw -> v23')
print('ok')
