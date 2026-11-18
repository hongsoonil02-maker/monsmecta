# -*- coding: utf-8 -*-
import os
import re

# 1. Update scripts/build_all_100ml_tight_labels.py
bld_100_path = r"scripts/build_all_100ml_tight_labels.py"
with open(bld_100_path, "r", encoding="utf-8") as f:
    text = f.read()

# Replace HTML template for dose-box-single
old_dose_html = '''                            <div class="dose-box-single">
                                <span class="title">용법 및 용량 :</span>
                                <span class="desc">{dosage_desc}</span>
                                <span class="sub">{dosage_sub}</span>
                            </div>'''

new_dose_html = '''                            <div class="dose-box-single">
                                <div class="dose-row1">
                                    <span class="title">용법 및 용량 :</span>
                                    <span class="desc">{dosage_desc}</span>
                                </div>
                                <div class="dose-row2">
                                    <span class="sub">{dosage_sub}</span>
                                </div>
                            </div>'''

text = text.replace(old_dose_html, new_dose_html)

# Replace CSS for .dose-box-single
old_css_dose = re.search(r'\.dose-box-single\s*\{[^}]*\}\s*\.dose-box-single \.title\s*\{[^}]*\}\s*\.dose-box-single \.desc\s*\{[^}]*\}\s*\.dose-box-single \.sub\s*\{[^}]*\}', text)
if old_css_dose:
    new_css_dose = '''.dose-box-single {
            border-radius: 0.5mm;
            padding: 0.40mm 0.85mm 0.45mm;
            display: flex;
            flex-direction: column;
            justify-content: center;
            gap: 0.20mm;
            margin: 0.20mm 0;
        }
        .dose-box-single .dose-row1 {
            display: flex;
            align-items: baseline;
            gap: 0.40mm;
            font-size: 1.40mm;
            line-height: 1.20;
            white-space: nowrap;
        }
        .dose-box-single .dose-row2 {
            display: flex;
            align-items: baseline;
            text-align: left;
            font-size: 1.25mm;
            line-height: 1.15;
            white-space: nowrap;
        }
        .dose-box-single .title {
            font-weight: 900;
            flex-shrink: 0;
        }
        .dose-box-single .desc {
            font-weight: 800;
        }
        .dose-box-single .sub {
            font-weight: 700;
        }'''
    text = text[:old_css_dose.start()] + new_css_dose + text[old_css_dose.end():]

with open(bld_100_path, "w", encoding="utf-8") as f:
    f.write(text)
print("Updated scripts/build_all_100ml_tight_labels.py")

# 2. Update public/assets/labels/generate_all_11_modern_labels.py
gen_modern_path = r"public/assets/labels/generate_all_11_modern_labels.py"
with open(gen_modern_path, "r", encoding="utf-8") as f:
    text = f.read()

# Replace HTML
text = text.replace(
    '<div class="dose-t">용법 및 용량: <span>{prod[\'dose_t\']}</span> <span class="dose-opt">- 증상에 따라 조절 가능</span></div>',
    '<div class="dose-t">용법 및 용량: <span>{prod[\'dose_t\']}</span></div>\n              <div class="dose-sub">- 증상에 따라 조절 가능</div>'
)

# Replace base CSS
old_base_dose = '''.dose {{ background: #eff6ff; border-radius: 1.200mm; border-left: 0.800mm solid #3b82f6; }}
.dose-t {{ font-weight: 900; color: #1d4ed8; }}
.dose-t span {{ font-weight: 900; }}
.dose-opt {{ font-weight: 700; color: #4b5563; }}
.dose-s {{ font-weight: 700; color: #64748b; }}'''

new_base_dose = '''.dose {{ background: #eff6ff; border-radius: 1.200mm; border-left: 0.800mm solid #3b82f6; display: flex; flex-direction: column; text-align: left; }}
.dose-t {{ font-weight: 900; color: #1d4ed8; }}
.dose-t span {{ font-weight: 900; }}
.dose-sub {{ font-weight: 700; color: #4b5563; text-align: left; }}'''

text = text.replace(old_base_dose, new_base_dose)

# Replace size-100 CSS
old_100_dose = re.search(r'body\.size-100 \.dose \{\{ padding:[^}]*\}\}\s*body\.size-100 \.dose-t \{\{ [^}]*\}\}\s*body\.size-100 \.dose-t span:first-child \{\{ [^}]*\}\}\s*body\.size-100 \.dose-opt \{\{ [^}]*\}\}', text)
if old_100_dose:
    new_100_dose = '''body.size-100 .dose {{ padding: 0.350mm 0.800mm; gap: 0.150mm; }}
body.size-100 .dose-t {{ font-size: 1.350mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.400mm; white-space: nowrap; }}
body.size-100 .dose-t span:first-child {{ font-size: 1.380mm; font-weight: 900; }}
body.size-100 .dose-sub {{ font-size: 1.150mm; font-weight: 700; color: #4b5563; text-align: left; }}'''
    text = text[:old_100_dose.start()] + new_100_dose + text[old_100_dose.end():]

# Replace size-30 CSS
old_30_dose = re.search(r'body\.size-30 \.dose \{\{ padding:[^}]*\}\}\s*body\.size-30 \.dose-t \{\{ [^}]*\}\}\s*body\.size-30 \.dose-t span:first-child \{\{ [^}]*\}\}\s*body\.size-30 \.dose-opt \{\{ [^}]*\}\}', text)
if old_30_dose:
    new_30_dose = '''body.size-30 .dose {{ padding: 0.200mm 0.500mm; gap: 0.100mm; }}
body.size-30 .dose-t {{ font-size: 0.950mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.250mm; white-space: nowrap; }}
body.size-30 .dose-t span:first-child {{ font-size: 0.980mm; font-weight: 900; }}
body.size-30 .dose-sub {{ font-size: 0.800mm; font-weight: 700; color: #4b5563; text-align: left; }}'''
    text = text[:old_30_dose.start()] + new_30_dose + text[old_30_dose.end():]

with open(gen_modern_path, "w", encoding="utf-8") as f:
    f.write(text)
print("Updated generate_all_11_modern_labels.py")

# 3. Update public/assets/labels/01_monsmecta_original_youth.html
youth_path = r"public/assets/labels/01_monsmecta_original_youth.html"
with open(youth_path, "r", encoding="utf-8") as f:
    text = f.read()

# Replace HTML
text = text.replace(
    '<div class="dose-t">용법 및 용량: <span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span> <span class="dose-opt">- 증상에 따라 조절 가능</span></div>',
    '<div class="dose-t">용법 및 용량: <span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span></div>\n              <div class="dose-sub">- 증상에 따라 조절 가능</div>'
)

# Base CSS
old_base_youth = '''.dose { background: #eff6ff; border-radius: 1.200mm; border-left: 0.800mm solid #3b82f6; }
.dose-t { font-weight: 900; color: #1d4ed8; }
.dose-t span { font-weight: 900; }
.dose-opt { font-weight: 700; color: #4b5563; }
.dose-s { font-weight: 700; color: #64748b; }'''

new_base_youth = '''.dose { background: #eff6ff; border-radius: 1.200mm; border-left: 0.800mm solid #3b82f6; display: flex; flex-direction: column; text-align: left; }
.dose-t { font-weight: 900; color: #1d4ed8; }
.dose-t span { font-weight: 900; }
.dose-sub { font-weight: 700; color: #4b5563; text-align: left; }'''

text = text.replace(old_base_youth, new_base_youth)

# size-100 CSS
old_100_youth = re.search(r'body\.size-100 \.dose \{ padding:[^}]*\}\s*body\.size-100 \.dose-t \{ [^}]*\}\s*body\.size-100 \.dose-t span:first-child \{ [^}]*\}\s*body\.size-100 \.dose-opt \{ [^}]*\}', text)
if old_100_youth:
    new_100_youth = '''body.size-100 .dose { padding: 0.350mm 0.800mm; gap: 0.150mm; }
body.size-100 .dose-t { font-size: 1.350mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.400mm; white-space: nowrap; }
body.size-100 .dose-t span:first-child { font-size: 1.380mm; font-weight: 900; }
body.size-100 .dose-sub { font-size: 1.150mm; font-weight: 700; color: #4b5563; text-align: left; }'''
    text = text[:old_100_youth.start()] + new_100_youth + text[old_100_youth.end():]

# size-30 CSS
old_30_youth = re.search(r'body\.size-30 \.dose \{ padding:[^}]*\}\s*body\.size-30 \.dose-t \{ [^}]*\}\s*body\.size-30 \.dose-t span:first-child \{ [^}]*\}\s*body\.size-30 \.dose-opt \{ [^}]*\}', text)
if old_30_youth:
    new_30_youth = '''body.size-30 .dose { padding: 0.200mm 0.500mm; gap: 0.100mm; }
body.size-30 .dose-t { font-size: 0.950mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.250mm; white-space: nowrap; }
body.size-30 .dose-t span:first-child { font-size: 0.980mm; font-weight: 900; }
body.size-30 .dose-sub { font-size: 0.800mm; font-weight: 700; color: #4b5563; text-align: left; }'''
    text = text[:old_30_youth.start()] + new_30_youth + text[old_30_youth.end():]

with open(youth_path, "w", encoding="utf-8") as f:
    f.write(text)
print("Updated 01_monsmecta_original_youth.html")

