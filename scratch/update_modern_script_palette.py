with open('public/assets/labels/generate_all_11_modern_labels.py', 'r', encoding='utf-8') as f:
    content = f.read()

target = '''    "02": {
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

# 인코딩된 한글이 깨져있을 수 있으므로 정규식이나 유연한 치환 사용
import re

pattern = r'    "02": \{.*?tag": "DEEP ORANGE".*?\},.*?"03": \{.*?tag": "DEEP BLUE".*?\},'
replacement = '''    "02": {
        "deep": "#2a1408", "deep_sub": "#1a0c05", "bg": "#100703",
        "primary": "#f97316", "point": "#fb923c", "accent": "#fdba74",
        "card_bg": "#fffaf5", "ing_bg": "#fff7ed", "sub_bg": "#ffedd5",
        "legal_border": "#f97316", "legal_head": "#2a1408", "legal_head_txt": "#fdba74",
        "tag": "LIGHT ORANGE", "color_name": "라이트 오렌지"
    },
    "03": {
        "deep": "#0b2642", "deep_sub": "#06192d", "bg": "#03101e",
        "primary": "#0284c7", "point": "#38bdf8", "accent": "#7dd3fc",
        "card_bg": "#f0f9ff", "ing_bg": "#e0f2fe", "sub_bg": "#bae6fd",
        "legal_border": "#0284c7", "legal_head": "#0b2642", "legal_head_txt": "#7dd3fc",
        "tag": "LIGHT SKY BLUE", "color_name": "라이트 스카이블루"
    },'''

new_content, count = re.subn(pattern, replacement, content, flags=re.DOTALL)
print(f"Replaced {count} occurrences.")

if count > 0:
    with open('public/assets/labels/generate_all_11_modern_labels.py', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Modern labels script updated successfully.")

