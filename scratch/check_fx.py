import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('public/assets/labels/03_monsmecta_renal_youth.html', 'r', encoding='utf-8') as f:
    text = f.read()

s = text.find('class="fx"')
print(text[s-5:s+1200])

