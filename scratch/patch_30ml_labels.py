path = "scripts/generate_all_30ml_labels.py"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update front effects handling
old_fx = '''    note_html = f'<span class="eff-note">{row2[2]}</span>' if len(row2) > 2 and row2[2] else ""
    row2_items = []
    if row2[0]: row2_items.append(f'<span class="eff-item"><span class="eff-dot"></span>{row2[0]}</span>')
    if row2[1]: row2_items.append(f'<span class="eff-item"><span class="eff-dot"></span>{row2[1]}</span>')
    row2_joined = "\\n                            ".join(row2_items)
    if note_html:
        row2_joined += f"\\n                            {note_html}"'''

new_fx = '''    note_html = f'<span class="eff-note">{row2[2]}</span>' if len(row2) > 2 and row2[2] else ""
    row2_items = []
    if row2[0]: row2_items.append(f'<span class="eff-item"><span class="eff-dot"></span>{row2[0]}</span>')
    if row2[1]: row2_items.append(f'<span class="eff-item"><span class="eff-dot"></span>{row2[1]}</span>')
    row2_joined = "\\n                            ".join(row2_items)
    if note_html:
        note_row_html = f\'\'\'                        <div class="effects-row" style="justify-content: flex-end; margin-top: 0.10mm; margin-bottom: 0;">
                            {note_html}
                        </div>\'\'\'
    else:
        note_row_html = ""'''

assert old_fx in text, "Could not find old_fx in scripts/generate_all_30ml_labels.py"
text = text.replace(old_fx, new_fx)

# 2. Update HTML template
old_card_tpl = '''                    <div class="effects-card">
                        <div class="effects-row">
{row1_html}
                        </div>
                        <div class="effects-row">
                            {row2_joined}
                        </div>
                    </div>'''

new_card_tpl = '''                    <div class="effects-card">
                        <div class="effects-row">
{row1_html}
                        </div>
                        <div class="effects-row">
                            {row2_joined}
                        </div>
{note_row_html}
                    </div>'''

assert old_card_tpl in text, "Could not find old_card_tpl"
text = text.replace(old_card_tpl, new_card_tpl)

# 3. Update CSS for .eff-note
old_eff_css = '''.eff-note {{
            font-size: 1.05mm;
            color: {p["neon_sub"]};
            font-weight: 700;
            line-height: 1;
            white-space: nowrap;
            opacity: 0.95;
        }}'''

new_eff_css = '''.eff-note {{
            font-size: 0.95mm;
            color: {p["neon_sub"]};
            font-weight: 700;
            line-height: 1;
            white-space: nowrap;
            margin-left: auto;
            text-align: right;
        }}'''

assert old_eff_css in text, "Could not find old_eff_css"
text = text.replace(old_eff_css, new_eff_css)

# 4. Update dose-box CSS
old_dose_box_css = '''.dose-box {{
            background: {p["neon"]}22;
            border: 0.12mm solid {p["neon"]};
            border-radius: 0.35mm;
            padding: 0.22mm 0.45mm;
            display: flex;
            align-items: center;
            justify-content: space-between;
            line-height: 1;
            box-sizing: border-box;
            flex-wrap: wrap;
            gap: 0.15mm;
        }}
        .dose-title {{
            font-size: 1.16mm;
            font-weight: 900;
            color: {p["neon"]};
            white-space: nowrap;
            line-height: 1;
            display: inline-flex;
            align-items: center;
        }}
        .dose-desc {{
            font-size: 1.25mm;
            font-weight: 900;
            color: #ffffff;
            white-space: nowrap;
            line-height: 1;
            display: inline-flex;
            align-items: center;
        }}
        .dose-sub {{
            font-size: 1.02mm;
            color: #f1f5f9;
            font-weight: 700;
            white-space: nowrap;
            line-height: 1;
            display: inline-flex;
            align-items: center;
        }}'''

new_dose_box_css = '''.dose-box {{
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

assert old_dose_box_css in text, "Could not find old_dose_box_css"
text = text.replace(old_dose_box_css, new_dose_box_css)

# 5. Update HTML for dose-box
old_dose_html = '''                    <!-- 용법 및 용량 -->
                    <div class="dose-box">
                        <div style="display:flex; align-items:center; gap:0.3mm;">
                            <span class="dose-title">용법 및 용량 :</span>
                            <span class="dose-desc">{p["dosage_desc"]}</span>
                        </div>
                        <span class="dose-sub">{p["dosage_sub"]}</span>
                    </div>'''

new_dose_html = '''                    <!-- 용법 및 용량 -->
                    <div class="dose-box">
                        <div class="dose-row1">
                            <span class="dose-title">용법 및 용량 :</span>
                            <span class="dose-desc">{p["dosage_desc"]}</span>
                        </div>
                        <div class="dose-row2">
                            <span class="dose-sub">{p["dosage_sub"]}</span>
                        </div>
                    </div>'''

assert old_dose_html in text, "Could not find old_dose_html"
text = text.replace(old_dose_html, new_dose_html)

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("Successfully updated scripts/generate_all_30ml_labels.py")

