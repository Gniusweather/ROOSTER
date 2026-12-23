#!/usr/bin/env python3
from pathlib import Path

html = Path('index.html').read_text()

# Add feestdagen line in personCard for GMA January 2027
old = '''${isGma ? (() => {
          const base = contractBase(current);
          const ot = gmaOvertime(current, total);
          const otColor = ot > 0 ? '#fbbf24' : (ot < 0 ? '#94a3b8' : accent);
          const otLabel = ot > 0 ? ('+' + ot + 'U') : (ot + 'U');
          return `<div class="person-card-row">OVERUREN <span style="color:${otColor}">${otLabel}</span></div>
          <div style="font-size:9px;color:var(--ts);margin-top:-2px;margin-bottom:4px">contract ${base}u · totaal ${total}u</div>`;
        })() : ''}'''

new = '''${isGma ? (() => {
          const base = contractBase(current);
          const ot = gmaOvertime(current, total);
          const otColor = ot > 0 ? '#fbbf24' : (ot < 0 ? '#94a3b8' : accent);
          const otLabel = ot > 0 ? ('+' + ot + 'U') : (ot + 'U');
          let feestdagen = '';
          if(current === 'January' && (typeof mode !== 'undefined' && mode === '2027')){
            feestdagen = `<div class="person-card-row">FEESTDAGEN <span style="color:#f87171">4U</span></div>
          <div style="font-size:9px;color:var(--ts);margin-top:-2px;margin-bottom:4px">Nieuwjaar 4u × 25.9 = 103.60 XCG</div>`;
          }
          return `<div class="person-card-row">OVERUREN <span style="color:${otColor}">${otLabel}</span></div>
          <div style="font-size:9px;color:var(--ts);margin-top:-2px;margin-bottom:4px">contract ${base}u · totaal ${total}u</div>
          ${feestdagen}`;
        })() : ''}'''

if old in html:
    html = html.replace(old, new, 1)
    print('added feestdagen')
else:
    print('pattern not found')
    i = html.find('OVERUREN')
    print(html[i-200:i+300])

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v25'" in sw:
    sw = sw.replace("'rooster-v25'", "'rooster-v26'")
    Path('sw.js').write_text(sw)
    print('sw -> v26')

Path('index.html').write_text(html)
print('ok')
