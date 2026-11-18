import sys
import io
import os

sys.path.insert(0, 'scripts')
from generate_all_30ml_labels import PRODUCTS

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

for idx, p in enumerate(PRODUCTS):
    raw_lines = p.get('raw_mat_lines', p.get('raw_materials', []))
    print(f"[{idx+1:02d}] {p['id']} ({p.get('name_ko')}) lines count={len(raw_lines)}:")
    for l in raw_lines:
        print(f"     '{l}'")
