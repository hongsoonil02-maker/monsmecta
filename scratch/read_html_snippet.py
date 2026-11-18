import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('public/assets/labels/01_몬스멕타_100ml_라벨.html', encoding='utf-8') as f:
    text = f.read()

idx = text.find('사료의 성분등록번호')
if idx != -1:
    print(text[idx:idx+1500])
