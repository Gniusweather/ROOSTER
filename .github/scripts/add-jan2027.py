#!/usr/bin/env python3
from pathlib import Path

html = Path('index.html').read_text()

# Full January 2027 PRESET for all people
new_preset = '''const PRESET2027 = {
  January:[
    {date:1, day:'VR', qpi:'A', jpa:'X', ays:'D*', fca:'R', gma2:'KW', op:'Nieuwjaar'},
    {date:2, day:'ZA', qpi:'A', jpa:'R', ays:'D', fca:'X', gma2:'X', op:''},
    {date:3, day:'ZO', qpi:'X', jpa:'R', ays:'A', fca:'D', gma2:'X', op:''},
    {date:4, day:'MA', qpi:'R', jpa:'X', ays:'A', fca:'D*', gma2:'K', op:''},
    {date:5, day:'DI', qpi:'R', jpa:'D*', ays:'X', fca:'A', gma2:'K', op:''},
    {date:6, day:'WO', qpi:'X', jpa:'D*', ays:'R', fca:'A', gma2:'K', op:''},
    {date:7, day:'DO', qpi:'D*', jpa:'A', ays:'R', fca:'X', gma2:'K', op:'D*=16:00-20:00'},
    {date:8, day:'VR', qpi:'D*', jpa:'A', ays:'X', fca:'R', gma2:'K', op:'D=08:00-20:00'},
    {date:9, day:'ZA', qpi:'A', jpa:'X', ays:'D', fca:'R', gma2:'X', op:'K=08:00-16:00'},
    {date:10, day:'ZO', qpi:'A', jpa:'R', ays:'X', fca:'X', gma2:'X', op:''},
    {date:11, day:'MA', qpi:'X', jpa:'R', ays:'A', fca:'D*', gma2:'K', op:''},
    {date:12, day:'DI', qpi:'R', jpa:'X', ays:'A', fca:'D*', gma2:'K', op:''},
    {date:13, day:'WO', qpi:'R', jpa:'D*', ays:'X', fca:'A', gma2:'K', op:''},
    {date:14, day:'DO', qpi:'X', jpa:'D', ays:'R', fca:'A', gma2:'X', op:''},
    {date:15, day:'VR', qpi:'D*', jpa:'A', ays:'R', fca:'X', gma2:'K', op:''},
    {date:16, day:'ZA', qpi:'D', jpa:'A', ays:'VAK', fca:'R', gma2:'X', op:''},
    {date:17, day:'ZO', qpi:'A', jpa:'X', ays:'VAK', fca:'R=D', gma2:'X', op:''},
    {date:18, day:'MA', qpi:'A', jpa:'R', ays:'VAK', fca:'X', gma2:'K=D', op:''},
    {date:19, day:'DI', qpi:'X', jpa:'R=A', ays:'VAK', fca:'D', gma2:'X', op:''},
    {date:20, day:'WO', qpi:'R=A', jpa:'X', ays:'VAK', fca:'D*', gma2:'K', op:''},
    {date:21, day:'DO', qpi:'R', jpa:'D*', ays:'X', fca:'A', gma2:'KW', op:''},
    {date:22, day:'VR', qpi:'X', jpa:'D', ays:'X', fca:'A', gma2:'KW', op:''},
    {date:23, day:'ZA', qpi:'D', jpa:'A', ays:'VAK', fca:'X', gma2:'X', op:''},
    {date:24, day:'ZO', qpi:'D', jpa:'A', ays:'VAK', fca:'R', gma2:'X', op:''},
    {date:25, day:'MA', qpi:'A', jpa:'X', ays:'D*', fca:'R', gma2:'K', op:''},
    {date:26, day:'DI', qpi:'A', jpa:'R', ays:'D*', fca:'X', gma2:'K', op:''},
    {date:27, day:'WO', qpi:'X', jpa:'R', ays:'A', fca:'D*', gma2:'K', op:''},
    {date:28, day:'DO', qpi:'R', jpa:'X', ays:'A', fca:'D*', gma2:'K', op:''},
    {date:29, day:'VR', qpi:'R', jpa:'D*', ays:'X', fca:'A', gma2:'K', op:''},
    {date:30, day:'ZA', qpi:'X', jpa:'D', ays:'R', fca:'A', gma2:'X', op:''},
    {date:31, day:'ZO', qpi:'D', jpa:'A', ays:'R', fca:'X', gma2:'X', op:''},
  ]
};
'''

# Replace existing PRESET2027
import re
m = re.search(r'const PRESET2027 = \{[\s\S]*?\n\};', html)
if m:
    html = html[:m.start()] + new_preset + html[m.end():]
    print('replaced PRESET2027')
else:
    print('PRESET2027 not found')

# Ensure BUILTIN points to 2027 image
old_img = "January: '2027/january-2027.jpeg'"
if old_img not in html:
    html = html.replace("BUILTIN_IMGS = { October:", "BUILTIN_IMGS = { January: '2027/january-2027.jpeg', October:")
    print('added January image mapping')
else:
    print('image mapping already present')

# Bump SW
sw = Path('sw.js').read_text()
if "'rooster-v23'" in sw:
    sw = sw.replace("'rooster-v23'", "'rooster-v24'")
    Path('sw.js').write_text(sw)
    print('sw -> v24')

Path('index.html').write_text(html)
print('ok')
