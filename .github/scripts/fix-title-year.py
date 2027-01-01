#!/usr/bin/env python3
from pathlib import Path

html = Path('index.html').read_text()

old = "document.getElementById('hTitle').textContent = `${m} 2026`;"
new = "document.getElementById('hTitle').textContent = `${m} ${mode==='2027' ? '2027' : '2026'}`;"

if old in html:
    html = html.replace(old, new, 1)
    print('updated title')
else:
    print('pattern not found')
    i = html.find("hTitle').textContent = `${m}")
    print(html[i:i+100])

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v30'" in sw:
    sw = sw.replace("'rooster-v30'", "'rooster-v31'")
    Path('sw.js').write_text(sw)
    print('sw -> v31')

Path('index.html').write_text(html)
print('ok')
