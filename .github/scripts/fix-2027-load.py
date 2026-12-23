#!/usr/bin/env python3
from pathlib import Path

html = Path('index.html').read_text()

# Update 2027 click to reload January from PRESET2027
old = "b27.onclick=()=>{ mode='2027'; window._year='2027'; current='January'; render(); };"
new = '''b27.onclick=()=>{ 
    mode='2027'; 
    window._year='2027'; 
    current='January'; 
    // Reload January from PRESET2027
    if(typeof PRESET2027!=='undefined' && PRESET2027.January){
      store.January = PRESET2027.January.map(r=>({...r}));
    }
    render(); 
  };'''
if old in html:
    html = html.replace(old, new, 1)
    print('fixed 2027 click')
else:
    print('pattern not found')
    i = html.find('b27.onclick')
    print(html[i:i+200])

# Also update 2026 click to restore from PRESET if needed
old2 = "b.onclick=()=>{ mode='2026'; window._year='2026'; current=m; render(); };"
new2 = '''b.onclick=()=>{ 
    mode='2026'; 
    window._year='2026'; 
    current=m; 
    // Reload from PRESET if switching back
    if(PRESET[m] && !localStorage.getItem('r26_'+m)){
      store[m] = PRESET[m].map(r=>({...r}));
    }
    render(); 
  };'''
if old2 in html:
    html = html.replace(old2, new2, 1)
    print('fixed 2026 click')

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v24'" in sw:
    sw = sw.replace("'rooster-v24'", "'rooster-v25'")
    Path('sw.js').write_text(sw)
    print('sw -> v25')

Path('index.html').write_text(html)
print('ok')
