import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

for fname in ['src/components/Lineup.jsx', 'src/components/MonsmectaLineupSection.jsx', 'src/data/products.js']:
    if os.path.exists(fname):
        print(f"=== {fname} ===")
        with open(fname, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
            for i, l in enumerate(lines[:60]):
                print(f"{i+1}: {l}", end="")

