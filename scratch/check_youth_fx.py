import sys
sys.stdout.reconfigure(encoding='utf-8')

for name in ['01_monsmecta_original_youth.html', '02_monsmecta_hepamax_youth.html', '03_monsmecta_renal_youth.html']:
    with open(f'public/assets/labels/{name}', 'r', encoding='utf-8') as f:
        t = f.read()
    s = t.find('class="fx"')
    e = t.find('class="ing"')
    print(f"=== {name} ===")
    print(t[s:e].strip())

