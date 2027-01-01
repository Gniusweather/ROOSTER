#!/usr/bin/env python3
from pathlib import Path

html = Path('index.html').read_text()

# Add render2026 function before render2025
r2026 = '''
function calc2026Yearly(){
  const CONTRACT = 144;
  let totalHrs=0;
  const monthly = {};
  MONTHS.forEach(m=>{
    let hrs=0;
    (store[m]||[]).forEach(r=>{ hrs += hrs(r.gma2); });
    monthly[m] = hrs;
    totalHrs += hrs;
  });
  return { totalHrs, monthly, contract: CONTRACT*12 };
}

function render2026(){
  mode='2026';
  window._year='2026';
  document.querySelectorAll('.tab-btn').forEach(b=>{
    b.classList.remove('active');
    if(b.textContent.includes('2026')) b.classList.add('active');
  });
  document.getElementById('hTitle').textContent = 'GMA2 – 2026';
  document.getElementById('hSub').textContent = 'Jaaroverzicht – alle maanden';
  document.getElementById('personCards').innerHTML='';
  document.getElementById('uploadWrap').innerHTML='';
  const fr=document.querySelector('.filter-row');
  if(fr) fr.style.display='none';

  const stats = calc2026Yearly();
  const main = document.querySelector('.main');
  let rows = MONTHS.map(m=>{
    const h = stats.monthly[m]||0;
    const diff = h - 144;
    const col = diff>0 ? '#fbbf24' : (diff<0 ? '#94a3b8' : '#4ade80');
    const sign = diff>0 ? '+' : '';
    return `<tr style="border-bottom:1px solid rgba(255,255,255,0.04)">
      <td style="padding:8px;cursor:pointer;color:#60a5fa" onclick="mode='2026';current='${m}';render();">${m}</td>
      <td style="padding:8px;text-align:right;color:#4ade80">${h}u</td>
      <td style="padding:8px;text-align:right;color:var(--ts)">144u</td>
      <td style="padding:8px;text-align:right;color:${col}">${sign}${diff}u</td>
    </tr>`;
  }).join('');

  main.innerHTML = `
    <div style="text-align:center;margin-bottom:16px">
      <div style="font-size:20px;font-weight:900;color:#f87171">GMA2 · Jaaroverzicht 2026</div>
      <div style="font-size:11px;color:var(--ts);margin-top:4px">Contracturen: ${stats.contract}u/jaar (144u/maand)</div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:16px">
      <div style="background:rgba(74,222,128,0.1);border:2px solid #4ade80;border-radius:12px;padding:14px;text-align:center">
        <div style="font-size:10px;font-weight:700;color:#4ade80">TOTAAL GEWERKT</div>
        <div style="font-size:28px;font-weight:900;color:#4ade80">${stats.totalHrs}u</div>
      </div>
      <div style="background:rgba(251,191,36,0.08);border:2px solid #fbbf24;border-radius:12px;padding:14px;text-align:center">
        <div style="font-size:10px;font-weight:700;color:#fbbf24">OVERUREN</div>
        <div style="font-size:28px;font-weight:900;color:#fbbf24">${stats.totalHrs - stats.contract}u</div>
      </div>
    </div>
    <table style="width:100%;font-size:12px;border-collapse:collapse">
      <thead><tr style="background:#f87171;color:#111">
        <th style="padding:8px;text-align:left">MAAND</th>
        <th style="padding:8px;text-align:right">GEWERKT</th>
        <th style="padding:8px;text-align:right">CONTRACT</th>
        <th style="padding:8px;text-align:right">+/-</th>
      </tr></thead>
      <tbody>${rows}</tbody>
    </table>
    <div style="margin-top:16px;text-align:center">
      <button onclick="mode='2026';current='January';render();" style="background:#f87171;color:#111;border:none;padding:10px 20px;border-radius:8px;font-weight:700;cursor:pointer">Open January 2026</button>
    </div>
  `;
}
'''

# Insert before render2025
if 'function render2026' not in html:
    html = html.replace('function render2025(){', r2026 + '\nfunction render2025(){', 1)
    print('added render2026')
else:
    print('render2026 already exists')

# Update 2026 tab click to call render2026
old = "b26.onclick=()=>{ mode='2026'; window._year='2026'; current='January'; render(); };"
new = "b26.onclick=()=>{ render2026(); };"
if old in html:
    html = html.replace(old, new, 1)
    print('updated 2026 click')
else:
    print('2026 click not found')
    i = html.find('b26.onclick')
    print(html[i:i+150])

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v28'" in sw:
    sw = sw.replace("'rooster-v28'", "'rooster-v29'")
    Path('sw.js').write_text(sw)
    print('sw -> v29')

Path('index.html').write_text(html)
print('ok')
