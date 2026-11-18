import sys
import io
sys.path.insert(0, 'scripts')
from generate_all_30ml_labels import PRODUCTS

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

for idx, p in enumerate(PRODUCTS):
    print(f"[{idx+1:02d}] {p['id']:<15} {p.get('name_ko'):<20} : neon={p.get('neon')} sub={p.get('neon_sub')}")

