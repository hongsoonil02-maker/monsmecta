with open('public/assets/labels/generate_all_11_modern_labels.py', 'r', encoding='utf-8') as f:
    content = f.read()

import re

pattern = r'    "02": \{.*?tag": "WATERCOLOR RED".*?\},.*?"03": \{.*?tag": "WATERCOLOR BLUE".*?\},'
orig_replacement = '''    "02": {
        "deep": "#3a1205", "deep_sub": "#260b03", "bg": "#170601",
        "primary": "#ea4c10", "point": "#fb923c", "accent": "#f97316",
        "card_bg": "#fff7ed", "ing_bg": "#ffedd5", "sub_bg": "#fed7aa",
        "legal_border": "#fb923c", "legal_head": "#3a1205", "legal_head_txt": "#fb923c",
        "tag": "DEEP ORANGE", "color_name": "딥 오렌지"
    },
    "03": {
        "deep": "#0b203d", "deep_sub": "#06152a", "bg": "#030a17",
        "primary": "#2563eb", "point": "#60a5fa", "accent": "#3b82f6",
        "card_bg": "#eff6ff", "ing_bg": "#dbeafe", "sub_bg": "#bfdbfe",
        "legal_border": "#60a5fa", "legal_head": "#0b203d", "legal_head_txt": "#60a5fa",
        "tag": "DEEP BLUE", "color_name": "딥 블루"
    },'''

new_content, count = re.subn(pattern, orig_replacement, content, flags=re.DOTALL)
print(f"Replaced {count} occurrences in modern script.")

if count > 0:
    with open('public/assets/labels/generate_all_11_modern_labels.py', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Modern script restored to original Orange and Blue.")

