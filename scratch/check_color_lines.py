with open('scripts/generate_all_30ml_labels.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Hepamax lines:")
for j in range(60, 75):
    print(f"{j+1}: {lines[j]}", end="")

print("\nUrinary lines:")
for j in range(103, 118):
    print(f"{j+1}: {lines[j]}", end="")

