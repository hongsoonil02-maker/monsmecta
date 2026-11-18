import json
with open('public/assets/labels/all_11_products_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for p in data:
    print(f"Num: {p.get('num')} ID: {p.get('id')} Name: {p.get('brand_sub_name', p.get('name'))} tag: {p.get('tagline')}")

