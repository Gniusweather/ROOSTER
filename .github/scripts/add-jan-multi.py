#!/usr/bin/env python3
from pathlib import Path

html = Path('index.html').read_text()

# Add January to MULTI_PERSON_COLUMNS
old = '''  December: [
    {key:'gma2', label:'GMA', bold:true},
    {key:'jpa',  label:'JPA', bold:true},
    {key:'qpi',  label:'QPI', bold:false},
    {key:'ays',  label:'AYS', bold:false},
    {key:'fca',  label:'FCA', bold:false},
  ],
}'''
new = '''  December: [
    {key:'gma2', label:'GMA', bold:true},
    {key:'jpa',  label:'JPA', bold:true},
    {key:'qpi',  label:'QPI', bold:false},
    {key:'ays',  label:'AYS', bold:false},
    {key:'fca',  label:'FCA', bold:false},
  ],
  January: [
    {key:'gma2', label:'GMA', bold:true},
    {key:'jpa',  label:'JPA', bold:true},
    {key:'qpi',  label:'QPI', bold:false},
    {key:'ays',  label:'AYS', bold:false},
    {key:'fca',  label:'FCA', bold:false},
  ],
}'''
if old in html:
    html = html.replace(old, new, 1)
    print('added January multi columns')
else:
    print('pattern not found')

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v25'" in sw:
    sw = sw.replace("'rooster-v25'", "'rooster-v26'")
    Path('sw.js').write_text(sw)
    print('sw -> v26')

Path('index.html').write_text(html)
print('ok')
