#!/usr/bin/env python3
from pathlib import Path
import shutil

# Move existing 2026 images into 2026/
mappings = {
    'oktober-2026.jpg': '2026/oktober-2026.jpg',
    'november-2026.jpeg': '2026/november-2026.jpeg',
    'december-2026.jpeg': '2026/december-2026.jpeg',
}
for src, dst in mappings.items():
    p = Path(src)
    if p.exists():
        Path(dst).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, dst)
        print(f'copied {src} -> {dst}')
    else:
        print(f'missing {src}')

html = Path('index.html').read_text()

# Update BUILTIN_IMGS to use 2026/ folder
old_imgs = "BUILTIN_IMGS = { October: 'oktober-2026.jpg', November: 'november-2026.jpeg?v=20261105', December: 'december-2026.jpeg', January: '2027/january-2027.jpeg' };"
new_imgs = "BUILTIN_IMGS = { October: '2026/oktober-2026.jpg', November: '2026/november-2026.jpeg', December: '2026/december-2026.jpeg', January: '2027/january-2027.jpeg' };"
if old_imgs in html:
    html = html.replace(old_imgs, new_imgs, 1)
    print('updated BUILTIN_IMGS')
else:
    print('BUILTIN pattern not found')
    i = html.find('BUILTIN_IMGS')
    print(html[i:i+200])

# Default to January 2027
old_init = "mode = '2026';\nwindow._year = '2026';\ncurrent = MONTHS[_today.getMonth()];"
new_init = "mode = '2027';\nwindow._year = '2027';\ncurrent = 'January';"
if old_init in html:
    html = html.replace(old_init, new_init, 1)
    print('default set to January 2027')
else:
    print('init pattern not found')
    i = html.find("mode = '2026'")
    print(html[i-50:i+150])

# Ensure 2027 click reloads January
old_click = '''b27.onclick=()=>{ 
    mode='2027'; 
    window._year='2027'; 
    current='January'; 
    // Reload January from PRESET2027
    if(typeof PRESET2027!=='undefined' && PRESET2027.January){
      store.January = PRESET2027.January.map(r=>({...r}));
    }
    render(); 
  };'''
# If the multi-line version exists, leave it; otherwise update single-line
if 'store.January = PRESET2027.January' not in html:
    old_simple = "b27.onclick=()=>{ mode='2027'; window._year='2027'; current='January'; render(); };"
    new_simple = '''b27.onclick=()=>{ mode='2027'; window._year='2027'; current='January'; if(typeof PRESET2027!=='undefined' && PRESET2027.January){ store.January = PRESET2027.January.map(r=>({...r})); } render(); };'''
    if old_simple in html:
        html = html.replace(old_simple, new_simple, 1)
        print('updated 2027 click')

# Also load January 2027 on init if mode is 2027
old_build = 'buildTabs();\nrender();'
new_build = '''if(mode==='2027' && typeof PRESET2027!=='undefined' && PRESET2027.January){
  store.January = PRESET2027.January.map(r=>({...r}));
}
buildTabs();
render();'''
if old_build in html:
    html = html.replace(old_build, new_build, 1)
    print('added init load for 2027')

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v26'" in sw:
    sw = sw.replace("'rooster-v26'", "'rooster-v27'")
    Path('sw.js').write_text(sw)
    print('sw -> v27')

Path('index.html').write_text(html)
print('ok')
