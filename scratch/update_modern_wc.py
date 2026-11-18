with open('public/assets/labels/generate_all_11_modern_labels.py', 'r', encoding='utf-8') as f:
    content = f.read()

import re

pattern = r'    "02": \{.*?tag": "LIGHT ORANGE".*?\},.*?"03": \{.*?tag": "LIGHT SKY BLUE".*?\},'
replacement = '''    "02": {
        "deep": "#4c0519", "deep_sub": "#29030d", "bg": "#150106",
        "primary": "#e11d48", "point": "#fb7185", "accent": "#f43f5e",
        "card_bg": "#fff1f2", "ing_bg": "#ffe4e6", "sub_bg": "#fecdd3",
        "legal_border": "#f43f5e", "legal_head": "#4c0519", "legal_head_txt": "#fb7185",
        "tag": "WATERCOLOR RED", "color_name": "수채화 레드"
    },
    "03": {
        "deep": "#0c2a55", "deep_sub": "#061730", "bg": "#020a17",
        "primary": "#0284c7", "point": "#38bdf8", "accent": "#60a5fa",
        "card_bg": "#f0f9ff", "ing_bg": "#e0f2fe", "sub_bg": "#bae6fd",
        "legal_border": "#0ea5e9", "legal_head": "#0c2a55", "legal_head_txt": "#38bdf8",
        "tag": "WATERCOLOR BLUE", "color_name": "수채화 블루"
    },'''

new_content, count = re.subn(pattern, replacement, content, flags=re.DOTALL)
print(f"Replaced {count} occurrences in modern script.")

if count > 0:
    with open('public/assets/labels/generate_all_11_modern_labels.py', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Modern script updated successfully.")

