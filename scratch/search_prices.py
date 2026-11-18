import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

src_dir = r'c:\Users\master\monsmecta_landing\src'
results = []
for root, dirs, files in os.walk(src_dir):
    for f in files:
        if f.endswith(('.jsx', '.js', '.json')):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                txt = fp.read()
                for i, line in enumerate(txt.splitlines()):
                    if any(k in line for k in ['8,000', '10,000', '7,700', '15,000', '8,800', '11,000', '17,000', '22,000', '공급가', '소비자', '소비자가']):
                        results.append(f"{f}:{i+1}: {line.strip()[:120]}")

for r in results:
    print(r)
