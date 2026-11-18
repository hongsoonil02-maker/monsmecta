import json

with open('public/assets/labels/all_11_products_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for i, item in enumerate(data):
    print(f"[{i}] file: {item.get('file')}, title: {item.get('title')}, colors: {item.get('colors')}")
