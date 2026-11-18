with open("public/assets/labels/01_monsmecta_original_youth.html", "r", encoding="utf-8") as f:
    text = f.read()

pos = text.find('class="ing-body-30"')
snippet = text[pos:pos+2500]

import re
rows = re.findall(r'<div class="row">[\s\S]*?</div>\s*</div>', snippet)
print(f"Total rows found in ing-body-30: {len(rows)}")
for i, r in enumerate(rows):
    lines = [l.strip() for l in r.splitlines() if l.strip()]
    print(f"--- Row {i+1} ---")
    print("\n".join(lines[:6]))

