import re

path = "scripts/build_all_100ml_tight_labels.py"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update front effects handling
old_fx_py = '''    # 1. Front effects
    row1 = p["front_effects"][0]
    row2 = p["front_effects"][1]
    
    note_html = f'<span class="eff-note">{row2[2]}</span>' if len(row2) > 2 and row2[2] else ""
    row1_html = f\'\'\'<span class="eff-item"><span class="eff-dot"></span>{row1[0]}</span>
                                <span class="eff-item" style="margin-left:auto;"><span class="eff-dot"></span>{row1[1]}</span>\'\'\'
    
    row2_items = []
    if row2[0]: row2_items.append(f'<span class="eff-item"><span class="eff-dot"></span>{row2[0]}</span>')
    if row2[1]: row2_items.append(f'<span class="eff-item" style="margin-left:2.5mm;"><span class="eff-dot"></span>{row2[1]}</span>')
    row2_joined = "\\n                                ".join(row2_items)
    if note_html:
        row2_joined += f"\\n                                {note_html}"'''

new_fx_py = '''    # 1. Front effects
    row1 = p["front_effects"][0]
    row2 = p["front_effects"][1]
    
    note_html = f'<span class="eff-note">{row2[2]}</span>' if len(row2) > 2 and row2[2] else ""
    row1_html = f\'\'\'<span class="eff-item"><span class="eff-dot"></span>{row1[0]}</span>
                                <span class="eff-item" style="margin-left:auto;"><span class="eff-dot"></span>{row1[1]}</span>\'\'\'
    
    row2_items = []
    if row2[0]: row2_items.append(f'<span class="eff-item"><span class="eff-dot"></span>{row2[0]}</span>')
    if row2[1]: row2_items.append(f'<span class="eff-item" style="margin-left:auto;"><span class="eff-dot"></span>{row2[1]}</span>')
    row2_joined = "\\n                                ".join(row2_items)
    if note_html:
        note_row_html = f\'\'\'<div class="effects-row" style="justify-content: flex-end; margin-top: 0.15mm; margin-bottom: 0;">
                                {note_html}
                            </div>\'\'\'
    else:
        note_row_html = ""'''

assert old_fx_py in text, "Could not find old_fx_py in scripts/build_all_100ml_tight_labels.py"
text = text.replace(old_fx_py, new_fx_py)

# 2. Update core-effects-box template in both cards
old_box_tpl = '''                        <div class="core-effects-box">
                            <div class="box-tag-label">핵심 효능</div>
                            <div class="effects-row" style="margin-top: 0.5mm;">
                                {row1_html}
                            </div>
                            <div class="effects-row">
                                {row2_joined}
                            </div>
                        </div>'''

new_box_tpl = '''                        <div class="core-effects-box">
                            <div class="box-tag-label">핵심 효능</div>
                            <div class="effects-row" style="margin-top: 0.5mm;">
                                {row1_html}
                            </div>
                            <div class="effects-row">
                                {row2_joined}
                            </div>
                            {note_row_html}
                        </div>'''

count_box = text.count(old_box_tpl)
assert count_box >= 2, f"Expected at least 2 occurrences of old_box_tpl, found {count_box}"
text = text.replace(old_box_tpl, new_box_tpl)

# 3. Update CSS for .eff-note
old_eff_note_css = '''.eff-note {{
            font-size: 1.35mm;
            color: {neon_sub};
            font-weight: 700;
            margin-left: auto;
        }}'''

new_eff_note_css = '''.eff-note {{
            font-size: 1.30mm;
            color: {neon_sub};
            font-weight: 700;
            margin-left: auto;
            text-align: right;
            line-height: 1;
        }}'''

assert old_eff_note_css in text, "Could not find old_eff_note_css"
text = text.replace(old_eff_note_css, new_eff_note_css)

# 4. Update CSS for .dose-box-single
old_dose_css = '''        /* 용법용량 1줄 콤팩트 */
        .dose-box-single {{
            border-radius: 0.5mm;
            padding: 0.45mm 0.85mm;
            display: flex;
            align-items: baseline;
            gap: 0.60mm;
            font-size: 1.55mm;
            line-height: 1.25;
            white-space: nowrap;
            margin: 0; /* 상하 균등 여백 배분 */
        }}
        .dose-box-single .title {{
            font-weight: 900;
            flex-shrink: 0;
        }}
        .dose-box-single .desc {{
            font-weight: 800;
        }}
        .dose-box-single .sub {{
            font-size: 1.35mm;
            font-weight: 700;
        }}'''

new_dose_css = '''        /* 용법용량 2줄 레이아웃 (한글 좌측 맞춤 정렬) */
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

assert old_dose_css in text, "Could not find old_dose_css"
text = text.replace(old_dose_css, new_dose_css)

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("Successfully updated scripts/build_all_100ml_tight_labels.py")

