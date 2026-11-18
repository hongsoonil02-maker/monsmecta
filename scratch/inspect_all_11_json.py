import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('public/assets/labels/all_11_products_data.json', encoding='utf-8') as f:
    data = json.load(f)

for idx in [1, 2]:
    print(f"[{idx}] {data[idx]['title']}:")
    print(json.dumps(data[idx]['colors'], indent=2))
