with open('scripts/build_all_100ml_tight_labels.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if '.grid-overlay {' in l:
        for j in range(i, min(len(lines), i + 20)):
            print(f"{j+1}: {lines[j]}", end="")
        break

