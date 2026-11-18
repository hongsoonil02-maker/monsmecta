import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('public/assets/labels/01_monsmecta_original_youth.html', 'r', encoding='utf-8') as f:
    text = f.read()

s = text.find('class="dose"')
print("=== DOSE HTML ===")
print(text[s:s+300])

import re
css_matches = re.findall(r'\.dose[^{]*\{[^}]*\}', text)
print("=== DOSE CSS ===")
for m in css_matches:
    print(m)

