# -*- coding: utf-8 -*-
import re

# 1. Update public/assets/labels/generate_all_11_modern_labels.py
gen_modern_path = r"public/assets/labels/generate_all_11_modern_labels.py"
with open(gen_modern_path, "r", encoding="utf-8") as f:
    text = f.read()

# Palette 02 -> Deep Orange
old_p02 = '''    "02": {
        "deep": "#381e05", "deep_sub": "#271403", "bg": "#180b02",
        "primary": "#d97706", "point": "#fbbf24", "accent": "#f59e0b",
        "card_bg": "#fffbeb", "ing_bg": "#fef3c7", "sub_bg": "#fed7aa",
        "legal_border": "#fbbf24", "legal_head": "#381e05", "legal_head_txt": "#fbbf24",
        "tag": "AMBER GOLD", "color_name": "골드 앰버"
    },'''
new_p02 = '''    "02": {
        "deep": "#3a1205", "deep_sub": "#260b03", "bg": "#170601",
        "primary": "#ea4c10", "point": "#fb923c", "accent": "#f97316",
        "card_bg": "#fff7ed", "ing_bg": "#ffedd5", "sub_bg": "#fed7aa",
        "legal_border": "#fb923c", "legal_head": "#3a1205", "legal_head_txt": "#fb923c",
        "tag": "DEEP ORANGE", "color_name": "딥 오렌지"
    },'''
text = text.replace(old_p02, new_p02)

# Palette 03 -> Deep Blue
old_p03 = '''    "03": {
        "deep": "#1e1645", "deep_sub": "#140e33", "bg": "#0a061f",
        "primary": "#6366f1", "point": "#a5b4fc", "accent": "#818cf8",
        "card_bg": "#eef2ff", "ing_bg": "#e0e7ff", "sub_bg": "#c7d2fe",
        "legal_border": "#a5b4fc", "legal_head": "#1e1645", "legal_head_txt": "#a5b4fc",
        "tag": "INDIGO VIOLET", "color_name": "인디고 바이올렛"
    },'''
new_p03 = '''    "03": {
        "deep": "#0b203d", "deep_sub": "#06152a", "bg": "#030a17",
        "primary": "#2563eb", "point": "#60a5fa", "accent": "#3b82f6",
        "card_bg": "#eff6ff", "ing_bg": "#dbeafe", "sub_bg": "#bfdbfe",
        "legal_border": "#60a5fa", "legal_head": "#0b203d", "legal_head_txt": "#60a5fa",
        "tag": "DEEP BLUE", "color_name": "딥 블루"
    },'''
text = text.replace(old_p03, new_p03)

# Dose font sizes for size-100 and size-30
text = re.sub(
    r'body\.size-100 \.dose-t \{ font-size: [^;]+; font-weight: 900; display: flex; align-items: baseline; gap: [^;]+; white-space: nowrap; \}',
    'body.size-100 .dose-t { font-size: 1.450mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.500mm; white-space: nowrap; }',
    text
)
text = re.sub(
    r'body\.size-100 \.dose-t span:first-child \{ font-size: [^;]+; font-weight: 900; \}',
    'body.size-100 .dose-t span:first-child { font-size: 1.500mm; font-weight: 900; }',
    text
)
text = re.sub(
    r'body\.size-100 \.dose-opt \{ font-size: [^;]+; font-weight: 700; color: #4b5563; \}',
    'body.size-100 .dose-opt { font-size: 1.150mm; font-weight: 700; color: #4b5563; }',
    text
)
text = re.sub(
    r'body\.size-30 \.dose-t \{ font-size: [^;]+; font-weight: 900; display: flex; align-items: baseline; gap: [^;]+; white-space: nowrap; \}',
    'body.size-30 .dose-t { font-size: 0.960mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.300mm; white-space: nowrap; }',
    text
)
text = re.sub(
    r'body\.size-30 \.dose-t span:first-child \{ font-size: [^;]+; font-weight: 900; \}',
    'body.size-30 .dose-t span:first-child { font-size: 0.980mm; font-weight: 900; }',
    text
)
text = re.sub(
    r'body\.size-30 \.dose-opt \{ font-size: [^;]+; font-weight: 700; color: #4b5563; \}',
    'body.size-30 .dose-opt { font-size: 0.820mm; font-weight: 700; color: #4b5563; }',
    text
)

# Date: 2026.10.20 -> 2026.11.20
text = text.replace("<span>제조일자: 2026.10.20</span>", "<span>제조일자: 2026.11.20</span>")
text = text.replace("2026. 10. 20.", "2026. 11. 20.")
text = text.replace("2026.10.20", "2026.11.20")

with open(gen_modern_path, "w", encoding="utf-8") as f:
    f.write(text)
print("Updated generate_all_11_modern_labels.py")

# 2. Update public/assets/labels/generate_youth_labels.py
gen_youth_path = r"public/assets/labels/generate_youth_labels.py"
with open(gen_youth_path, "r", encoding="utf-8") as f:
    text = f.read()

# Update PRODUCTS for 02 (Deep Orange) and 03 (Deep Blue)
text = text.replace(
    '("02", "hepamax",     "헤파맥스",       "#451a03", "#b45309", "#fde047"),',
    '("02", "hepamax",     "헤파맥스",       "#431206", "#ea4c10", "#fed7aa"),'
)
text = text.replace(
    '("03", "renal",       "레날디톡스",     "#1e1b4b", "#4f46e5", "#c7d2fe"),',
    '("03", "renal",       "레날디톡스",     "#0b203d", "#2563eb", "#bfdbfe"),'
)

with open(gen_youth_path, "w", encoding="utf-8") as f:
    f.write(text)
print("Updated generate_youth_labels.py")

# 3. Update public/assets/labels/01_monsmecta_original_youth.html
youth_01_path = r"public/assets/labels/01_monsmecta_original_youth.html"
with open(youth_01_path, "r", encoding="utf-8") as f:
    text = f.read()

# Dose HTML
text = text.replace(
    '<div class="dose-t">용법 및 용량: <span>1일 1~2ml / 체중 5kg</span> <span class="dose-opt">- 증상에 따라 조절 가능</span></div>',
    '<div class="dose-t">용법 및 용량: <span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span> <span class="dose-opt">- 증상에 따라 조절 가능</span></div>'
)

# Dose CSS size-100
text = re.sub(
    r'body\.size-100 \.dose-t \{ font-size: [^;]+; font-weight: 900; display: flex; align-items: baseline; gap: [^;]+; white-space: nowrap; \}',
    'body.size-100 .dose-t { font-size: 1.450mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.500mm; white-space: nowrap; }',
    text
)
text = re.sub(
    r'body\.size-100 \.dose-t span:first-child \{ font-size: [^;]+; font-weight: 900; \}',
    'body.size-100 .dose-t span:first-child { font-size: 1.500mm; font-weight: 900; }',
    text
)
text = re.sub(
    r'body\.size-100 \.dose-opt \{ font-size: [^;]+; font-weight: 700; color: #4b5563; \}',
    'body.size-100 .dose-opt { font-size: 1.150mm; font-weight: 700; color: #4b5563; }',
    text
)

# Dose CSS size-30
text = re.sub(
    r'body\.size-30 \.dose-t \{ font-size: [^;]+; font-weight: 900; display: flex; align-items: baseline; gap: [^;]+; white-space: nowrap; \}',
    'body.size-30 .dose-t { font-size: 0.960mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.300mm; white-space: nowrap; }',
    text
)
text = re.sub(
    r'body\.size-30 \.dose-t span:first-child \{ font-size: [^;]+; font-weight: 900; \}',
    'body.size-30 .dose-t span:first-child { font-size: 0.980mm; font-weight: 900; }',
    text
)
text = re.sub(
    r'body\.size-30 \.dose-opt \{ font-size: [^;]+; font-weight: 700; color: #4b5563; \}',
    'body.size-30 .dose-opt { font-size: 0.820mm; font-weight: 700; color: #4b5563; }',
    text
)

# Date
text = text.replace("<span>제조일자: 2026.10.20</span>", "<span>제조일자: 2026.11.20</span>")
text = text.replace("2026. 10. 20.", "2026. 11. 20.")
text = text.replace("2026.10.20", "2026.11.20")

# Badge
text = text.replace("30ml 정품 규격", "본제 1L 기준")
text = text.replace("100ml 정품 규격", "본제 1L 기준")

with open(youth_01_path, "w", encoding="utf-8") as f:
    f.write(text)
print("Updated 01_monsmecta_original_youth.html")

# 4. Update scripts/generate_all_30ml_labels.py
gen_30_path = r"scripts/generate_all_30ml_labels.py"
with open(gen_30_path, "r", encoding="utf-8") as f:
    text = f.read()

# Hepamax colors
old_hepa = '''        "neon": "#ffd700",
        "neon_sub": "#fbbf24",
        "neon_pale": "#fef08a",
        "border": "#d97706",
        "bg_gradient": "linear-gradient(135deg, #2a1205 0%, #150802 50%, #0d0c05 100%)",
        "top_bar": "linear-gradient(90deg, #b45309, #f59e0b, #fef08a, #b45309)",'''
new_hepa = '''        "neon": "#ea580c",
        "neon_sub": "#fb923c",
        "neon_pale": "#fed7aa",
        "border": "#c2410c",
        "bg_gradient": "linear-gradient(135deg, #3d1406 0%, #230b02 50%, #150601 100%)",
        "top_bar": "linear-gradient(90deg, #c2410c, #ea580c, #fed7aa, #c2410c)",'''
text = text.replace(old_hepa, new_hepa)

# Renal colors
old_renal = '''        "neon": "#818cf8",
        "neon_sub": "#a5b4fc",
        "neon_pale": "#c7d2fe",
        "border": "#6366f1",
        "bg_gradient": "linear-gradient(135deg, #180b2d 0%, #0b071a 50%, #050d14 100%)",
        "top_bar": "linear-gradient(90deg, #6366f1, #818cf8, #a5b4fc, #6366f1)",'''
new_renal = '''        "neon": "#3b82f6",
        "neon_sub": "#60a5fa",
        "neon_pale": "#bfdbfe",
        "border": "#2563eb",
        "bg_gradient": "linear-gradient(135deg, #0b203d 0%, #06152a 50%, #030c18 100%)",
        "top_bar": "linear-gradient(90deg, #1d4ed8, #3b82f6, #93c5fd, #1d4ed8)",'''
text = text.replace(old_renal, new_renal)

# Dosages
text = text.replace('"dosage_desc": "1일 1~2ml / 체중 5kg",', '"dosage_desc": "1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준",')
text = text.replace('"dosage_sub": "( 1 펌프 = 약 1ml ) - 증상에 따라 조절 가능"', '"dosage_sub": "- 증상에 따라 조절 가능"')

# Dates
text = text.replace("2026. 10. 20.", "2026. 11. 20.")
text = text.replace("2026.10.20", "2026.11.20")

with open(gen_30_path, "w", encoding="utf-8") as f:
    f.write(text)
print("Updated scripts/generate_all_30ml_labels.py")

# 5. Update scripts/build_all_100ml_tight_labels.py
bld_100_path = r"scripts/build_all_100ml_tight_labels.py"
with open(bld_100_path, "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace('ing_header_ref = "100ml 정품 규격"', 'ing_header_ref = "본제 1L 기준"')
text = text.replace('ing_header_ref = "30ml 정품 규격"', 'ing_header_ref = "본제 1L 기준"')
text = text.replace("2026. 10. 20.", "2026. 11. 20.")
text = text.replace("2026.10.20", "2026.11.20")

# Adjust dose-box font size slightly so full text fits seamlessly
text = re.sub(
    r'\.dose-box-single \{\s*border-radius: 0\.5mm;\s*padding: 0\.45mm 0\.85mm;\s*display: flex;\s*align-items: baseline;\s*gap: 0\.60mm;\s*font-size: 1\.55mm;',
    '.dose-box-single {\n            border-radius: 0.5mm;\n            padding: 0.45mm 0.85mm;\n            display: flex;\n            align-items: baseline;\n            gap: 0.50mm;\n            font-size: 1.40mm;',
    text
)

# Warning item 3 hanging indent / bullet alignment
old_warn_html = '<li class="warn-item-orig"><span>3) 제품에 대하여 문의하실 경우 제조원 또는 판매원으로 연락하여 주시기 바랍니다</span></li>'
new_warn_html = '<li class="warn-item-orig" style="padding-left:1.880mm;text-indent:-1.880mm;"><span>3) 제품에 대하여 문의하실 경우 제조원 또는 판매원으로 연락하여 주시기 바랍니다</span></li>'
text = text.replace(old_warn_html, new_warn_html)

with open(bld_100_path, "w", encoding="utf-8") as f:
    f.write(text)
print("Updated scripts/build_all_100ml_tight_labels.py")

# 6. Update standalone monsmecta_100ml_modern.html & monsmecta_30ml_modern.html
for mpath in [r"public/assets/labels/monsmecta_100ml_modern.html", r"public/assets/labels/monsmecta_30ml_modern.html"]:
    with open(mpath, "r", encoding="utf-8") as f:
        mtext = f.read()
    mtext = mtext.replace("100ml 정품 규격", "본제 1L 기준")
    mtext = mtext.replace("30ml 정품 규격", "본제 1L 기준")
    mtext = mtext.replace("1일 1~2ml / 체중 5kg", "1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준")
    mtext = mtext.replace("( 1 펌프 = 약 1ml ) - 증상에 따라 조절 가능", "- 증상에 따라 조절 가능")
    mtext = mtext.replace("2026. 10. 20.", "2026. 11. 20.")
    mtext = mtext.replace("2026.10.20", "2026.11.20")
    with open(mpath, "w", encoding="utf-8") as f:
        f.write(mtext)
    print(f"Updated {mpath}")

