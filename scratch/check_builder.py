with open('scripts/build_all_100ml_tight_labels.py', 'r', encoding='utf-8') as f:
    text = f.read()

print("File length:", len(text))
for line in text.splitlines()[:50]:
    if 'import' in line or 'hepamax' in line.lower() or 'palette' in line.lower() or 'color' in line.lower():
        print(line)

