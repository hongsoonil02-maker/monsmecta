import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
with open(r'C:\Users\master\monsmecta_landing\lineup_db_clean.json', 'r', encoding='utf-8') as f:
    db = json.load(f)

for code, d in db.items():
    print(f"*** {code}: {d['title']} ({d['en']}) ***")
    print('Tagline:', d['tagline'])
    print('Effects:', d['effects'])
    print('Ing count:', len(d['ingredients']))
    for ing in d['ingredients'][:5]:
        print('  -', ing)
    print('Feed Type:', d['feed_type'])
    print('Feed Raw:', d['feed_raw'][:60] if d['feed_raw'] else '')
    print('Feed Eff:', d['feed_eff'])
    print('-'*50)

