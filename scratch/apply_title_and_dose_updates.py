import re
import os

# ==============================================================================
# 1. Update scripts/build_all_100ml_tight_labels.py
# ==============================================================================
path_100 = "scripts/build_all_100ml_tight_labels.py"
with open(path_100, "r", encoding="utf-8") as f:
    t100 = f.read()

# Replace title logic in render_tight_100ml_label_html
old_title_py = '''    if p["id"] == "monsmecta":
        title_font_size = "7.2mm"
        en_title_font_size = "3.0mm"
        en_letter_spacing = "0.10em"
        calib_title = "몬스멕타™"
    else:
        title_font_size = "5.6mm"
        en_title_font_size = "2.55mm"
        en_letter_spacing = "0.07em"
        calib_title = f"몬스멕타™ {p['name_ko'].replace('몬스멕타 ', '')}"'''

new_title_py = '''    if p["id"] == "monsmecta":
        title_html = '<h1 class="main-title">몬스멕타<span class="tm-mark">™</span></h1>'
        en_title_font_size = "3.0mm"
        en_letter_spacing = "0.10em"
        calib_title = "몬스멕타™"
    else:
        sub_name = p['name_ko'].replace('몬스멕타 ', '').strip()
        if p["id"] == "urinary":
            sub_name = "레날 디톡스"
        title_html = f\'\'\'<div class="title-2tier">
                                <div class="t-main">몬스멕타<span class="tm-mark">™</span></div>
                                <div class="t-sub">{sub_name}</div>
                            </div>\'\'\'
        en_title_font_size = "2.55mm"
        en_letter_spacing = "0.07em"
        calib_title = f"몬스멕타™ {sub_name}"'''

assert old_title_py in t100, "Could not find old_title_py in build_all_100ml_tight_labels.py"
t100 = t100.replace(old_title_py, new_title_py)

# In HTML: replace <h1 class="main-title">{name_ko_display}</h1> with {title_html}
t100 = t100.replace('<h1 class="main-title">{name_ko_display}</h1>', '{title_html}')

# Add .title-2tier CSS right after .main-title CSS
old_main_title_css = '''.main-title {{
            font-size: {title_font_size};
            font-weight: 900;
            color: #ffffff;
            letter-spacing: -0.03em;
            line-height: 1.05;
            text-shadow: 0 0 2.5mm rgba({hex_to_rgb(neon)}, 0.7);
            margin-bottom: 0.45mm;
        }}'''

new_main_title_css = '''.main-title {{
            font-size: 7.2mm;
            font-weight: 900;
            color: #ffffff;
            letter-spacing: -0.03em;
            line-height: 1.05;
            text-shadow: 0 0 2.5mm rgba({hex_to_rgb(neon)}, 0.7);
            margin-bottom: 0.45mm;
        }}
        .title-2tier {{
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            line-height: 1;
            margin-bottom: 0.35mm;
        }}
        .title-2tier .t-main {{
            font-size: 5.20mm;
            font-weight: 900;
            color: #ffffff;
            letter-spacing: -0.02em;
            line-height: 1.02;
            text-shadow: 0 0 2.0mm rgba({hex_to_rgb(neon)}, 0.7);
        }}
        .title-2tier .t-sub {{
            font-size: 4.30mm;
            font-weight: 900;
            color: {neon};
            letter-spacing: -0.02em;
            line-height: 1.05;
            margin-top: 0.25mm;
            text-shadow: 0 0 1.5mm rgba({hex_to_rgb(neon)}, 0.5);
        }}'''

assert old_main_title_css in t100, "Could not find old_main_title_css"
t100 = t100.replace(old_main_title_css, new_main_title_css)

# Update dose-box-single HTML (replace 2 rows with flex label + content)
old_100_dose_html = '''                            <div class="dose-box-single">
                                <div class="dose-row1">
                                    <span class="title">용법 및 용량 :</span>
                                    <span class="desc">{dosage_desc}</span>
                                </div>
                                <div class="dose-row2">
                                    <span class="sub">{dosage_sub}</span>
                                </div>
                            </div>'''

new_100_dose_html = '''                            <div class="dose-box-single">
                                <span class="title">용법 및 용량 :</span>
                                <div class="dose-content">
                                    <span class="desc">{dosage_desc}</span>
                                    <span class="sub">{dosage_sub}</span>
                                </div>
                            </div>'''

assert old_100_dose_html in t100, "Could not find old_100_dose_html"
t100 = t100.replace(old_100_dose_html, new_100_dose_html)

# Update dose-box-single CSS
old_100_dose_css = '''        /* 용법용량 2줄 레이아웃 (한글 좌측 맞춤 정렬) */
        .dose-box-single {{
            border-radius: 0.5mm;
            padding: 0.35mm 0.85mm 0.40mm;
            display: flex;
            flex-direction: column;
            justify-content: center;
            gap: 0.20mm;
            margin: 0.20mm 0;
            text-align: left;
        }}
        .dose-box-single .dose-row1 {{
            display: flex;
            align-items: baseline;
            gap: 0.40mm;
            font-size: 1.40mm;
            line-height: 1.20;
            white-space: nowrap;
            text-align: left;
        }}
        .dose-box-single .dose-row2 {{
            display: flex;
            align-items: baseline;
            text-align: left;
            font-size: 1.25mm;
            line-height: 1.15;
            white-space: nowrap;
        }}
        .dose-box-single .title {{
            font-weight: 900;
            flex-shrink: 0;
        }}
        .dose-box-single .desc {{
            font-weight: 800;
        }}
        .dose-box-single .sub {{
            font-weight: 700;
            text-align: left;
        }}'''

new_100_dose_css = '''        /* 용법용량 2줄 레이아웃 (2번째 줄 '1일' 하단 수직 정렬) */
        .dose-box-single {{
            border-radius: 0.5mm;
            padding: 0.35mm 0.85mm 0.40mm;
            display: flex;
            align-items: flex-start;
            gap: 0.45mm;
            margin: 0.20mm 0;
            text-align: left;
        }}
        .dose-box-single .title {{
            font-weight: 900;
            font-size: 1.40mm;
            line-height: 1.25;
            white-space: nowrap;
            flex-shrink: 0;
        }}
        .dose-box-single .dose-content {{
            display: flex;
            flex-direction: column;
            gap: 0.15mm;
            text-align: left;
        }}
        .dose-box-single .desc {{
            font-weight: 800;
            font-size: 1.40mm;
            line-height: 1.25;
            white-space: nowrap;
            text-align: left;
        }}
        .dose-box-single .sub {{
            font-weight: 700;
            font-size: 1.25mm;
            line-height: 1.20;
            white-space: nowrap;
            text-align: left;
        }}'''

assert old_100_dose_css in t100, "Could not find old_100_dose_css"
t100 = t100.replace(old_100_dose_css, new_100_dose_css)

with open(path_100, "w", encoding="utf-8") as f:
    f.write(t100)
print("Updated scripts/build_all_100ml_tight_labels.py")


# ==============================================================================
# 2. Update scripts/generate_all_30ml_labels.py
# ==============================================================================
path_30 = "scripts/generate_all_30ml_labels.py"
with open(path_30, "r", encoding="utf-8") as f:
    t30 = f.read()

# Update urinary name_ko to have space: 몬스멕타 레날 디톡스
t30 = t30.replace('"name_ko": "몬스멕타 레날디톡스"', '"name_ko": "몬스멕타 레날 디톡스"')

# Replace title in template
old_30_h1 = '<h1 class="main-title">{p["name_ko"]}</h1>'
# We will create a title_html variable before html template
old_render_start = 'def render_html(p):'
# In render_html(p):
new_30_title_logic = '''def render_html(p):
    if p["id"] == "monsmecta":
        title_html = '<h1 class="main-title">몬스멕타<span class="tm-mark">™</span></h1>'
    else:
        sub_name = p['name_ko'].replace('몬스멕타 ', '').strip()
        title_html = f\'\'\'<div class="title-2tier">
                        <div class="t-main">몬스멕타<span class="tm-mark">™</span></div>
                        <div class="t-sub">{sub_name}</div>
                    </div>\'\'\''''

t30 = t30.replace(old_render_start, new_30_title_logic)
t30 = t30.replace(old_30_h1, '{title_html}')

# Add .title-2tier CSS to 30ml
old_30_title_css = '''.main-title {{
            font-size: 3.95mm;
            font-weight: 900;
            color: #ffffff;
            line-height: 1.0;
            letter-spacing: -0.03em;
            text-shadow: 0 0 1.2mm rgba(255, 255, 255, 0.5), 0 1px 2px #000;
            margin-bottom: 0.04mm;
        }}'''

new_30_title_css = '''.main-title {{
            font-size: 3.95mm;
            font-weight: 900;
            color: #ffffff;
            line-height: 1.0;
            letter-spacing: -0.03em;
            text-shadow: 0 0 1.2mm rgba(255, 255, 255, 0.5), 0 1px 2px #000;
            margin-bottom: 0.04mm;
        }}
        .title-2tier {{
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            line-height: 1;
            margin-bottom: 0.05mm;
        }}
        .title-2tier .t-main {{
            font-size: 3.35mm;
            font-weight: 900;
            color: #ffffff;
            letter-spacing: -0.02em;
            line-height: 1.0;
            text-shadow: 0 0 1.0mm rgba({hex_to_rgb(p["neon"])}, 0.6);
        }}
        .title-2tier .t-sub {{
            font-size: 2.75mm;
            font-weight: 900;
            color: {p["neon"]};
            letter-spacing: -0.02em;
            line-height: 1.05;
            margin-top: 0.12mm;
            text-shadow: 0 0 0.8mm rgba({hex_to_rgb(p["neon"])}, 0.5);
        }}'''

assert old_30_title_css in t30, "Could not find old_30_title_css"
t30 = t30.replace(old_30_title_css, new_30_title_css)

# Update dose box in 30ml
old_30_dose_html = '''                    <!-- 용법 및 용량 -->
                    <div class="dose-box">
                        <div class="dose-row1">
                            <span class="dose-title">용법 및 용량 :</span>
                            <span class="dose-desc">{p["dosage_desc"]}</span>
                        </div>
                        <div class="dose-row2">
                            <span class="dose-sub">{p["dosage_sub"]}</span>
                        </div>
                    </div>'''

new_30_dose_html = '''                    <!-- 용법 및 용량 -->
                    <div class="dose-box">
                        <span class="dose-title">용법 및 용량 :</span>
                        <div class="dose-content">
                            <span class="dose-desc">{p["dosage_desc"]}</span>
                            <span class="dose-sub">{p["dosage_sub"]}</span>
                        </div>
                    </div>'''

assert old_30_dose_html in t30, "Could not find old_30_dose_html"
t30 = t30.replace(old_30_dose_html, new_30_dose_html)

# Update dose box CSS in 30ml
old_30_dose_css = '''.dose-box {{
            background: {p["neon"]}22;
            border: 0.12mm solid {p["neon"]};
            border-radius: 0.35mm;
            padding: 0.25mm 0.45mm;
            display: flex;
            flex-direction: column;
            justify-content: center;
            line-height: 1.15;
            box-sizing: border-box;
            gap: 0.15mm;
            text-align: left;
        }}
        .dose-box .dose-row1 {{
            display: flex;
            align-items: baseline;
            gap: 0.30mm;
            white-space: nowrap;
            text-align: left;
        }}
        .dose-box .dose-row2 {{
            display: flex;
            align-items: baseline;
            white-space: nowrap;
            text-align: left;
        }}
        .dose-title {{
            font-size: 1.05mm;
            font-weight: 900;
            color: {p["neon"]};
            line-height: 1;
            flex-shrink: 0;
        }}
        .dose-desc {{
            font-size: 1.05mm;
            font-weight: 900;
            color: #ffffff;
            line-height: 1;
        }}
        .dose-sub {{
            font-size: 0.95mm;
            color: #f1f5f9;
            font-weight: 700;
            line-height: 1;
            text-align: left;
        }}'''

new_30_dose_css = '''.dose-box {{
            background: {p["neon"]}22;
            border: 0.12mm solid {p["neon"]};
            border-radius: 0.35mm;
            padding: 0.25mm 0.45mm;
            display: flex;
            align-items: flex-start;
            gap: 0.30mm;
            box-sizing: border-box;
            text-align: left;
        }}
        .dose-title {{
            font-size: 1.05mm;
            font-weight: 900;
            color: {p["neon"]};
            line-height: 1.20;
            white-space: nowrap;
            flex-shrink: 0;
        }}
        .dose-content {{
            display: flex;
            flex-direction: column;
            gap: 0.10mm;
            text-align: left;
        }}
        .dose-desc {{
            font-size: 1.05mm;
            font-weight: 900;
            color: #ffffff;
            line-height: 1.20;
            white-space: nowrap;
        }}
        .dose-sub {{
            font-size: 0.92mm;
            color: #f1f5f9;
            font-weight: 700;
            line-height: 1.15;
            white-space: nowrap;
            text-align: left;
        }}'''

assert old_30_dose_css in t30, "Could not find old_30_dose_css"
t30 = t30.replace(old_30_dose_css, new_30_dose_css)

with open(path_30, "w", encoding="utf-8") as f:
    f.write(t30)
print("Updated scripts/generate_all_30ml_labels.py")


# ==============================================================================
# 3. Update public/assets/labels/generate_all_11_modern_labels.py
# ==============================================================================
path_mod = "public/assets/labels/generate_all_11_modern_labels.py"
with open(path_mod, "r", encoding="utf-8") as f:
    tmod = f.read()

# Update sub_names for 03 to "레날 디톡스"
tmod = tmod.replace('"03": "레날디톡스"', '"03": "레날 디톡스"')

# Dose HTML
old_mod_dose_html = '''              <div class="dose-t">용법 및 용량: <span>{prod[\'dose_t\']}</span></div>
              <div class="dose-sub">- 증상에 따라 조절 가능</div>'''

new_mod_dose_html = '''              <div class="dose">
                <span class="dose-lbl">용법 및 용량:</span>
                <div class="dose-body">
                  <div class="dose-t"><span>{prod[\'dose_t\']}</span></div>
                  <div class="dose-sub">- 증상에 따라 조절 가능</div>
                </div>
              </div>'''

# In template: currently it's wrapped in <div class="dose">...</div>
# Let's see how <div class="dose"> was written
old_dose_wrapper = '''            <div class="dose">
              <div class="dose-t">용법 및 용량: <span>{prod[\'dose_t\']}</span></div>
              <div class="dose-sub">- 증상에 따라 조절 가능</div>
            </div>'''

new_dose_wrapper = '''            <div class="dose">
              <span class="dose-lbl">용법 및 용량:</span>
              <div class="dose-body">
                <div class="dose-t"><span>{prod[\'dose_t\']}</span></div>
                <div class="dose-sub">- 증상에 따라 조절 가능</div>
              </div>
            </div>'''

if old_dose_wrapper in tmod:
    tmod = tmod.replace(old_dose_wrapper, new_dose_wrapper)

# Update base CSS for .dose
old_mod_base_css = '''.dose {{ background: #eff6ff; border-radius: 1.200mm; border-left: 0.800mm solid #3b82f6; display: flex; flex-direction: column; text-align: left; }}
.dose-t {{ font-weight: 900; color: #1d4ed8; }}
.dose-t span {{ font-weight: 900; }}
.dose-sub {{ font-weight: 700; color: #4b5563; text-align: left; }}'''

new_mod_base_css = '''.dose {{ background: #eff6ff; border-radius: 1.200mm; border-left: 0.800mm solid #3b82f6; display: flex; align-items: flex-start; text-align: left; }}
.dose-lbl {{ font-weight: 900; color: #1d4ed8; white-space: nowrap; flex-shrink: 0; }}
.dose-body {{ display: flex; flex-direction: column; text-align: left; }}
.dose-t {{ font-weight: 900; color: #1d4ed8; }}
.dose-t span {{ font-weight: 900; color: #111827; }}
.dose-sub {{ font-weight: 700; color: #4b5563; text-align: left; white-space: nowrap; }}'''

if old_mod_base_css in tmod:
    tmod = tmod.replace(old_mod_base_css, new_mod_base_css)

# Update size-100 CSS
old_mod_100_css = '''.dose {{ padding: 0.350mm 0.800mm; gap: 0.150mm; }}
.dose-t {{ font-size: 1.350mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.400mm; white-space: nowrap; }}
.dose-t span:first-child {{ font-size: 1.380mm; font-weight: 900; }}
.dose-sub {{ font-size: 1.150mm; font-weight: 700; color: #4b5563; text-align: left; }}'''

new_mod_100_css = '''.dose {{ padding: 0.350mm 0.800mm; gap: 0.400mm; }}
.dose-lbl {{ font-size: 1.350mm; line-height: 1.25; }}
.dose-body {{ gap: 0.150mm; line-height: 1.25; }}
.dose-t span {{ font-size: 1.350mm; }}
.dose-sub {{ font-size: 1.150mm; font-weight: 700; color: #4b5563; text-align: left; line-height: 1.20; }}'''

if old_mod_100_css in tmod:
    tmod = tmod.replace(old_mod_100_css, new_mod_100_css)

# Update size-30 CSS
old_mod_30_css = '''.dose {{ padding: 0.200mm 0.500mm; gap: 0.100mm; }}
.dose-t {{ font-size: 0.950mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.250mm; white-space: nowrap; }}
.dose-t span:first-child {{ font-size: 0.980mm; font-weight: 900; }}
.dose-sub {{ font-size: 0.800mm; font-weight: 700; color: #4b5563; text-align: left; }}'''

new_mod_30_css = '''.dose {{ padding: 0.200mm 0.500mm; gap: 0.300mm; }}
.dose-lbl {{ font-size: 0.950mm; line-height: 1.20; }}
.dose-body {{ gap: 0.100mm; line-height: 1.20; }}
.dose-t span {{ font-size: 0.950mm; }}
.dose-sub {{ font-size: 0.800mm; font-weight: 700; color: #4b5563; text-align: left; line-height: 1.15; }}'''

if old_mod_30_css in tmod:
    tmod = tmod.replace(old_mod_30_css, new_mod_30_css)

with open(path_mod, "w", encoding="utf-8") as f:
    f.write(tmod)
print("Updated public/assets/labels/generate_all_11_modern_labels.py")


# ==============================================================================
# 4. Update public/assets/labels/01_monsmecta_original_youth.html
# ==============================================================================
path_y01 = "public/assets/labels/01_monsmecta_original_youth.html"
with open(path_y01, "r", encoding="utf-8") as f:
    ty01 = f.read()

old_y01_dose = '''            <div class="dose">
              <div class="dose-t">용법 및 용량: <span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span></div>
              <div class="dose-sub">- 증상에 따라 조절 가능</div>
            </div>'''

new_y01_dose = '''            <div class="dose">
              <span class="dose-lbl">용법 및 용량:</span>
              <div class="dose-body">
                <div class="dose-t"><span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span></div>
                <div class="dose-sub">- 증상에 따라 조절 가능</div>
              </div>
            </div>'''

ty01 = ty01.replace(old_y01_dose, new_y01_dose)

old_y01_base_css = """.dose { background: #eff6ff; border-radius: 1.200mm; border-left: 0.800mm solid #3b82f6; display: flex; flex-direction: column; text-align: left; }
.dose-t { font-weight: 900; color: #1d4ed8; }
.dose-t span { font-weight: 900; }
.dose-sub { font-weight: 700; color: #4b5563; text-align: left; }"""

new_y01_base_css = """.dose { background: #eff6ff; border-radius: 1.200mm; border-left: 0.800mm solid #3b82f6; display: flex; align-items: flex-start; text-align: left; }
.dose-lbl { font-weight: 900; color: #1d4ed8; white-space: nowrap; flex-shrink: 0; }
.dose-body { display: flex; flex-direction: column; text-align: left; }
.dose-t { font-weight: 900; color: #1d4ed8; }
.dose-t span { font-weight: 900; color: #111827; }
.dose-sub { font-weight: 700; color: #4b5563; text-align: left; white-space: nowrap; }"""

ty01 = ty01.replace(old_y01_base_css, new_y01_base_css)

old_y01_100_css = """.dose { padding: 0.350mm 0.800mm; gap: 0.150mm; }
.dose-t { font-size: 1.350mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.400mm; white-space: nowrap; }
.dose-t span:first-child { font-size: 1.380mm; font-weight: 900; }
.dose-sub { font-size: 1.150mm; font-weight: 700; color: #4b5563; text-align: left; }"""

new_y01_100_css = """.dose { padding: 0.350mm 0.800mm; gap: 0.400mm; }
.dose-lbl { font-size: 1.350mm; line-height: 1.25; }
.dose-body { gap: 0.150mm; line-height: 1.25; }
.dose-t span { font-size: 1.350mm; }
.dose-sub { font-size: 1.150mm; font-weight: 700; color: #4b5563; text-align: left; line-height: 1.20; }"""

ty01 = ty01.replace(old_y01_100_css, new_y01_100_css)

old_y01_30_css = """.dose { padding: 0.200mm 0.500mm; gap: 0.100mm; }
.dose-t { font-size: 0.950mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.250mm; white-space: nowrap; }
.dose-t span:first-child { font-size: 0.980mm; font-weight: 900; }
.dose-sub { font-size: 0.800mm; font-weight: 700; color: #4b5563; text-align: left; }"""

new_y01_30_css = """.dose { padding: 0.200mm 0.500mm; gap: 0.300mm; }
.dose-lbl { font-size: 0.950mm; line-height: 1.20; }
.dose-body { gap: 0.100mm; line-height: 1.20; }
.dose-t span { font-size: 0.950mm; }
.dose-sub { font-size: 0.800mm; font-weight: 700; color: #4b5563; text-align: left; line-height: 1.15; }"""

ty01 = ty01.replace(old_y01_30_css, new_y01_30_css)

with open(path_y01, "w", encoding="utf-8") as f:
    f.write(ty01)
print("Updated public/assets/labels/01_monsmecta_original_youth.html")


# ==============================================================================
# 5. Update public/assets/labels/generate_youth_labels.py
# ==============================================================================
path_youth = "public/assets/labels/generate_youth_labels.py"
with open(path_youth, "r", encoding="utf-8") as f:
    tyouth = f.read()

# Update PRODUCTS for 03 to "레날 디톡스"
tyouth = tyouth.replace('("03", "renal",       "레날디톡스",', '("03", "renal",       "레날 디톡스",')

with open(path_youth, "w", encoding="utf-8") as f:
    f.write(tyouth)
print("Updated public/assets/labels/generate_youth_labels.py")

print("\nALL FILES SUCCESSFULLY UPDATED!")

