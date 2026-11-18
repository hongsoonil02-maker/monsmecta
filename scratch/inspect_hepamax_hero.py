import sys
sys.stdout.reconfigure(encoding='utf-8')

for name in ['02_monsmecta_hepamax_youth.html', '02_monsmecta_hepamax_modern.html', '02_몬스멕타_헤파맥스_100ml_라벨.html']:
    print(f"=== {name} ===")
    with open(f'public/assets/labels/{name}', 'r', encoding='utf-8') as f:
        t = f.read()
    s = t.find('간 기능 보호')
    if s >= 0:
        print(t[s-50:s+500])
    else:
        print("NOT FOUND")

