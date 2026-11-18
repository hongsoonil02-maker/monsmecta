with open('public/assets/labels/generate_all_11_modern_labels.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[:120]):
    print(f"{i+1}: {l}", end="")
