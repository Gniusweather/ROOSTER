#!/usr/bin/env python3
from pathlib import Path
import re

html = Path('index.html').read_text()

# 1) Update hrs() to be year-aware
old_hrs = '''function hrs(v){
  if(!v) return 0;
  const s=v.toUpperCase().trim();
  if(s==='D*'||s==='D* 12U'||s==='R=D*') return 8;  // D* and reserve→D* are 8u
  if(s==='D'||s==='X/D'||s==='X=D') return 12;
  if(s==='A') return 12;
  if(s==='KW'||s==='R=KW') return 4;
  if(s==='R=A'||s==='R=D') return 12;
  if(s==='D*+KW') return 12; // D* (8u) + KW (4u) combined shift
  return 0;
}'''

new_hrs = '''function hrs(v){
  if(!v) return 0;
  const s=v.toUpperCase().trim();
  // 2027 hour rules (from January sheet legend)
  if(typeof mode !== 'undefined' && mode === '2027'){
    if(s==='D*'||s==='R=D*') return 4;           // D* = 16:00-20:00 (4u)
    if(s==='D'||s==='X/D'||s==='X=D'||s==='K=D') return 12;  // D = 08:00-20:00 (12u)
    if(s==='A') return 12;
    if(s==='K') return 8;                        // K = 08:00-16:00 (8u)
    if(s==='KW'||s==='R=KW') return 4;
    if(s==='R=A'||s==='R=D') return 12;
    return 0;
  }
  // 2026 and earlier
  if(s==='D*'||s==='D* 12U'||s==='R=D*') return 8;
  if(s==='D'||s==='X/D'||s==='X=D') return 12;
  if(s==='A') return 12;
  if(s==='KW'||s==='R=KW') return 4;
  if(s==='R=A'||s==='R=D') return 12;
  if(s==='D*+KW') return 12;
  return 0;
}'''

if old_hrs in html:
    html = html.replace(old_hrs, new_hrs, 1)
    print('updated hrs()')
else:
    print('WARN: hrs() not matched exactly')

# 2) Update badgeClass for K and K=D
old_badge = "if(s==='KW')         return 'b-kw';"
new_badge = "if(s==='KW'||s==='K') return 'b-kw';\n  if(s==='K=D')       return 'b-d';"
if old_badge in html:
    html = html.replace(old_badge, new_badge, 1)
    print('updated badgeClass')

# 3) Add PRESET2027 after PRESET
jan_preset = Path('.github/january_2027_preset.js').read_text().strip()
preset2027 = f'''\nconst PRESET2027 = {{\n  {jan_preset}\n}};\n'''
if 'PRESET2027' not in html:
    # Insert after PRESET closing
    idx = html.find('const PRESET = {')
    if idx < 0:
        raise SystemExit('PRESET not found')
    depth = 0
    started = False
    for i in range(idx, len(html)):
        if html[i] == '{':
            depth += 1
            started = True
        elif html[i] == '}':
            depth -= 1
            if started and depth == 0:
                html = html[:i+2] + preset2027 + html[i+2:]
                print('inserted PRESET2027')
                break
else:
    print('PRESET2027 already exists')

# 4) Update mode and store loading for 2027
# Change default mode comment and add 2027 store key
old_mode = "let mode    = '2026'; // '2026' | '2025'"
new_mode = "let mode    = '2026'; // '2025' | '2026' | '2027'"
if old_mode in html:
    html = html.replace(old_mode, new_mode, 1)
    print('updated mode comment')

# 5) Add 2027 tab button in buildTabs
old_tab = "b25.onclick=()=>{ mode='2025'; render2025(); };"
new_tab = "b25.onclick=()=>{ mode='2025'; render2025(); };\n  el.appendChild(b25);\n\n  // 2027 tab\n  const b27=document.createElement('button');\n  b27.className='tab-btn'+(mode==='2027'?' active':'');\n  b27.textContent='📂 2027';\n  b27.style.cssText='background:#1a1a2e;border-color:#60a5fa;color:#60a5fa;font-weight:800;';\n  b27.onclick=()=>{ mode='2027'; current='January'; render(); };\n  el.appendChild(b27);"
# Wait, original already appends b25. Need to insert before that append or after.
# Look for the append after onclick
old_append = "b25.onclick=()=>{ mode='2025'; render2025(); };\n  el.appendChild(b25);"
new_append = "b25.onclick=()=>{ mode='2025'; render2025(); };\n  el.appendChild(b25);\n\n  const b27=document.createElement('button');\n  b27.className='tab-btn'+(mode==='2027'?' active':'');\n  b27.textContent='📂 2027';\n  b27.style.cssText='background:#1a1a2e;border-color:#60a5fa;color:#60a5fa;font-weight:800;';\n  b27.onclick=()=>{ mode='2027'; current='January'; render(); };\n  el.appendChild(b27);"
if old_append in html:
    html = html.replace(old_append, new_append, 1)
    print('added 2027 tab')
else:
    print('WARN: tab append not matched')

# 6) Make render use PRESET2027 when mode is 2027
# Find store loading and make it year-aware, or override in render
# Simpler: in render(), if mode==='2027', use PRESET2027
old_store = "store[m] = d || (PRESET[m] ? PRESET[m].map(r=>({...r})) : emptyMonth(i));"
new_store = "const src = (mode==='2027' && typeof PRESET2027!=='undefined' && PRESET2027[m]) ? PRESET2027[m] : (PRESET[m]||null);\n  store[m] = d || (src ? src.map(r=>({...r})) : emptyMonth(i));"
if old_store in html:
    html = html.replace(old_store, new_store, 1)
    print('updated store loading')
else:
    print('WARN: store line not matched')

# 7) Update BUILTIN_IMGS for January 2027
old_bi = "BUILTIN_IMGS = { October: 'oktober-2026.jpg', November: 'november-2026.jpeg?v=20261105', December: 'december-2026.jpeg' };"
new_bi = "BUILTIN_IMGS = { October: 'oktober-2026.jpg', November: 'november-2026.jpeg?v=20261105', December: 'december-2026.jpeg', January: '2027/january-2027.jpeg' };"
if old_bi in html:
    html = html.replace(old_bi, new_bi, 1)
    print('updated BUILTIN_IMGS')
else:
    print('WARN: BUILTIN not matched')

# 8) Update title when in 2027
old_title = "document.getElementById('hTitle').textContent = current + ' 2026';"
# May not exist exactly. Search for hTitle updates in render
if "current + ' 2026'" in html:
    html = html.replace("current + ' 2026'", "current + ' ' + (mode==='2027'?'2027':'2026')", 1)
    print('updated title year')

Path('index.html').write_text(html)

# Bump SW
sw = Path('sw.js').read_text()
for v in ['rooster-v22','rooster-v21','rooster-v20']:
    if f"'{v}'" in sw:
        sw = sw.replace(f"'{v}'", "'rooster-v22'")
        print('sw -> v22')
        break
if '2027/january-2027.jpeg' not in sw:
    sw = sw.replace("']", "', './2027/january-2027.jpeg']")
Path('sw.js').write_text(sw)

# Create folder placeholders
Path('2026/.gitkeep').write_text('# 2026 roster images\n')
Path('2027/.gitkeep').write_text('# 2027 roster images\n')
print('created year folders')
print('ok')
