#!/usr/bin/env python3
from pathlib import Path

html = Path('index.html').read_text()

# Update 2026 tab click to reload January from PRESET (original 2026)
old = "b26.onclick=()=>{ render2026(); };"
new = '''b26.onclick=()=>{ 
    mode='2026'; 
    window._year='2026'; 
    // Reload January from original PRESET (2026 data)
    if(PRESET.January){ store.January = PRESET.January.map(r=>({...r})); }
    render2026(); 
  };'''
if old in html:
    html = html.replace(old, new, 1)
    print('updated 2026 click')
else:
    print('pattern not found')
    i = html.find('b26.onclick')
    print(html[i:i+150])

# Also update month clicks in 2026 overview to reload from PRESET
old2 = "onclick=\"mode='2026';current='${m}';render();\""
new2 = '''onclick="mode='2026';window._year='2026';current='${m}';if(PRESET['${m}']){store['${m}']=PRESET['${m}'].map(r=>({...r}));}render();"'''
if old2 in html:
    html = html.replace(old2, new2, 1)
    print('updated month clicks')
else:
    print('month click pattern not found')

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v31'" in sw:
    sw = sw.replace("'rooster-v31'", "'rooster-v32'")
    Path('sw.js').write_text(sw)
    print('sw -> v32')

Path('index.html').write_text(html)
print('ok')
