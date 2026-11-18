import sys

sys.stdout.reconfigure(encoding='utf-8')
with open('public/assets/labels/generate_all_11_modern_labels.py', 'r', encoding='utf-8') as f:
    for i in range(50):
        print(f.readline().strip())

