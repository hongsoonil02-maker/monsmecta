import json
with open('public/assets/labels/all_11_products_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(data[0].keys())

