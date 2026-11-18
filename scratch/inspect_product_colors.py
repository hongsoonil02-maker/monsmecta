import sys
import io
sys.path.insert(0, 'scripts')
from generate_all_30ml_labels import PRODUCTS

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

for p in PRODUCTS:
    if p['id'] in ['hepamax', 'urinary']:
        print(f"Product: {p['id']} - {p.get('name_ko')}")
        for k in ['neon', 'neon_sub', 'neon_pale', 'border', 'bg_gradient', 'top_bar']:
            print(f"  {k}: {p.get(k)}")

