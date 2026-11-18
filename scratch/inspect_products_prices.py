import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('src/data/products.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'id:' in l or 'name_ko:' in l or 'price:' in l or 'volume:' in l:
        print(f"{i+1}: {l.strip()}")

