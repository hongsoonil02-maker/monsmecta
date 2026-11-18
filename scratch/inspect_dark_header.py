with open('public/assets/labels/02_몬스멕타_헤파맥스_100ml_라벨.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'card-dark', text)]
for pos in matches:
    print(text[pos-100:pos+200])
    print("="*40)
