import sys
import json

sys.stdout.reconfigure(encoding='utf-8')
with open('public/assets/labels/generate_all_11_modern_labels.py', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('"id": "probiotics"')
print(text[idx:idx+2000])

