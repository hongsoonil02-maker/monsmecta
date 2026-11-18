with open('public/assets/labels/generate_all_11_modern_labels.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for j in range(35, 52):
    print(f"{j+1}: {lines[j]}", end="")

