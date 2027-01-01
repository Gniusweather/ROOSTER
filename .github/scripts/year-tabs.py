#!/usr/bin/env python3
from pathlib import Path

html = Path('index.html').read_text()

# Replace buildTabs to have year tabs: 2025, 2026, 2027
# Month tabs only show when in 2026 mode
old_build = '''function buildTabs(){
  const el=document.getElementById('tabs');
  el.innerHTML='';

  // 2025 tab first
  const b25=document.createElement('button');
  b25.className='tab-btn'+(mode==='2025'?' active':'');
  b25.textContent='📂 2025';
  b25.style.cssText='background:#1a2e1a;border-color:#4ade80;color:#4ade80;font-weight:800;';
  b25.onclick=()=>{ mode='2025'; render2025(); };
  el.appendChild(b25);

  const b27=document.createElement('button');
  b27.className='tab-btn'+(mode==='2027'?' active':'');
  b27.textContent='📂 2027';
  b27.style.cssText='background:#1a1a2e;border-color:#60a5fa;color:#60a5fa;font-weight:800;';
  b27.onclick=()=>{ 
    mode='2027'; 
    window._year='2027'; 
    current='January'; 
    // Reload January from PRESET2027
    if(typeof PRESET2027!=='undefined' && PRESET2027.January){
      store.January = PRESET2027.January.map(r=>({...r}));
    }
    render(); 
  };
  el.appendChild(b27);

  MONTHS.forEach(m=>{
    const b=document.createElement('button');
    const isActive = mode==='2026'&&m===current;
    b.className='tab-btn'+(isActive?' active':'');
    b.dataset.month = m;
    // Dot marks the real calendar month in the strip
    b.textContent = (m===_todayMonth) ? (m + ' ·') : m;
    b.onclick=()=>{ 
    mode='2026'; 
    window._year='2026'; 
    current=m; 
    // Reload from PRESET if switching back
    if(PRESET[m] && !localStorage.getItem('r26_'+m)){
      store[m] = PRESET[m].map(r=>({...r}));
    }
    render(); 
  };
    el.appendChild(b);
  });

  // Keep the active month tab visible in the horizontal strip
  requestAnimationFrame(()=>{
    const active = el.querySelector('.tab-btn.active');
    if(active) active.scrollIntoView({behavior:'smooth', inline:'center', block:'nearest'});
  });
}'''

new_build = '''function buildTabs(){
  const el=document.getElementById('tabs');
  el.innerHTML='';

  // Year tabs
  const b25=document.createElement('button');
  b25.className='tab-btn'+(mode==='2025'?' active':'');
  b25.textContent='📂 2025';
  b25.style.cssText='background:#1a2e1a;border-color:#4ade80;color:#4ade80;font-weight:800;';
  b25.onclick=()=>{ mode='2025'; window._year='2025'; render2025(); };
  el.appendChild(b25);

  const b26=document.createElement('button');
  b26.className='tab-btn'+(mode==='2026'?' active':'');
  b26.textContent='📂 2026';
  b26.style.cssText='background:#2e1a1a;border-color:#f87171;color:#f87171;font-weight:800;';
  b26.onclick=()=>{ mode='2026'; window._year='2026'; current='January'; render(); };
  el.appendChild(b26);

  const b27=document.createElement('button');
  b27.className='tab-btn'+(mode==='2027'?' active':'');
  b27.textContent='📂 2027';
  b27.style.cssText='background:#1a1a2e;border-color:#60a5fa;color:#60a5fa;font-weight:800;';
  b27.onclick=()=>{ 
    mode='2027'; 
    window._year='2027'; 
    current='January'; 
    if(typeof PRESET2027!=='undefined' && PRESET2027.January){
      store.January = PRESET2027.January.map(r=>({...r}));
    }
    render(); 
  };
  el.appendChild(b27);

  // Month tabs only when in 2026 mode
  if(mode==='2026'){
    MONTHS.forEach(m=>{
      const b=document.createElement('button');
      const isActive = m===current;
      b.className='tab-btn'+(isActive?' active':'');
      b.dataset.month = m;
      b.textContent = m;
      b.onclick=()=>{ mode='2026'; window._year='2026'; current=m; render(); };
      el.appendChild(b);
    });
  }

  // Month tabs for 2027 (only January for now)
  if(mode==='2027'){
    const b=document.createElement('button');
    b.className='tab-btn active';
    b.textContent='January';
    b.onclick=()=>{ current='January'; render(); };
    el.appendChild(b);
  }

  requestAnimationFrame(()=>{
    const active = el.querySelector('.tab-btn.active');
    if(active) active.scrollIntoView({behavior:'smooth', inline:'center', block:'nearest'});
  });
}'''

if old_build in html:
    html = html.replace(old_build, new_build, 1)
    print('replaced buildTabs')
else:
    print('buildTabs pattern not found')
    i = html.find('function buildTabs')
    print(html[i:i+200])

# Ensure default is 2027
old_init = "mode = '2027';\nwindow._year = '2027';\ncurrent = 'January';"
if old_init not in html:
    html = html.replace("mode = '2026';", "mode = '2027';", 1)
    html = html.replace("window._year = '2026';", "window._year = '2027';", 1)
    print('forced default to 2027')

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v27'" in sw:
    sw = sw.replace("'rooster-v27'", "'rooster-v28'")
    Path('sw.js').write_text(sw)
    print('sw -> v28')

Path('index.html').write_text(html)
print('ok')
