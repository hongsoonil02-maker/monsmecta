import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('public/assets/labels/all_11_products_data.json', encoding='utf-8') as f:
    products = json.load(f)

for p in products:
    feed_type_clean = p.get("feed_type", "").replace("l액상l", "(액상)/").replace("l", "/")
    print(f"{p.get('name_en', ''):<20} {p.get('name_ko', ''):<15} : {feed_type_clean}")
