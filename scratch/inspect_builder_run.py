with open('scripts/build_all_100ml_tight_labels.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("First 30 lines:")
for l in lines[:30]:
    print(l, end="")

print("\nLast 30 lines:")
for l in lines[-30:]:
    print(l, end="")

