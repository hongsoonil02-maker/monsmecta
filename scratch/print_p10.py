import sys, json
sys.stdout.reconfigure(encoding='utf-8')
with open('public/assets/labels/all_11_products_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(data[9]['file'])
print("ing_items len:", len(data[9]['ing_items']))
for it in data[9]['ing_items']:
    print(it)

