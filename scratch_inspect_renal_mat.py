import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('public/assets/labels/03_몬스멕타_레날_디톡스_100ml_라벨.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'사용한 원료', text)]
for idx in matches:
    print(text[max(0, idx-50):min(len(text), idx+250)])
