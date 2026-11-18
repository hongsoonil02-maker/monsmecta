import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('public/assets/labels/02_monsmecta_hepamax_youth.html', 'r', encoding='utf-8') as f:
    t = f.read()

import re
matches = re.findall(r'\.brand-sub[^{]*\{[^}]*\}', t)
for m in matches:
    print(m)

