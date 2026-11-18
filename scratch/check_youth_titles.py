import sys
sys.stdout.reconfigure(encoding='utf-8')

for name in ['01_monsmecta_original_youth.html', '02_monsmecta_hepamax_youth.html', '03_monsmecta_renal_youth.html']:
    with open(f'public/assets/labels/{name}', 'r', encoding='utf-8') as f:
        t = f.read()
    s = t.find('class="brand-')
    if s < 0:
        s = t.find('class="hero')
    if s < 0:
        s = t.find('class="title')
    print(f"=== {name} ===")
    print(t[s:s+400].strip())

