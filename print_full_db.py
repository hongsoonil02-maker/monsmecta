import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
with open(r'C:\Users\master\monsmecta_landing\full_lineup_db.json', 'r', encoding='utf-8') as f:
    db = json.load(f)

for code, d in db.items():
    print(f"=== {code}: {d['title']} ({d['en']}) ===")
    print('Tagline:', d['tagline'])
    print('Effects:', d['effects'])
    print('Ing count:', len(d['ingredients']))
    for ing in d['ingredients']:
        print('  *', ing['num'], ing['title'], ing.get('sub', ''))
    print('Legal Effects count:', len(d['legal_effs']))
    for le in d['legal_effs'][:3]:
        print('  -', le['roman'], le['text'])
    print('Feed Raw:', d['feed_raw'][:60])
    print()

