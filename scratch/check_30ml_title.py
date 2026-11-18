import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scripts/generate_all_30ml_labels.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'<h1[^>]*>.*?</h1>', text, re.DOTALL)
print("30ml h1 matches:")
for m in matches[:5]:
    print(m)

title_css = re.findall(r'\.main-title\b[^{]*\{[^}]*\}', text)
print("30ml title CSS:")
for c in title_css:
    print(c)

