import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open(r'C:\Users\master\monsmecta_landing\public\assets\labels\02_몬스멕타_헤파맥스_100ml_좌7_중간7_우3mm.html', 'r', encoding='utf-8') as f:
    text = f.read()

body_idx = text.find('<body')
print(text[body_idx:body_idx+2500])

