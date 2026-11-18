import sys

sys.stdout.reconfigure(encoding='utf-8')
with open('public/assets/labels/generate_all_11_modern_labels.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[:150]):
    if 'PRODUCTS' in l or 'probiotics' in l or '10_' in l:
        print(f"{i+1}: {l.strip()}")

