with open('scripts/build_all_100ml_tight_labels.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'feed-type-row' in l:
        start = max(0, i - 30)
        end = min(len(lines), i + 40)
        for j in range(start, end):
            print(f"{j+1}: {lines[j]}", end="")
        break
