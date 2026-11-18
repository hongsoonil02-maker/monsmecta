import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

file_path = 'scripts/build_all_100ml_tight_labels.py'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Base CSS replacement
old_css_block = '''        .tm-dual-grid {{
            display: flex;
            flex-direction: column;
            gap: 0.20mm;
            border-top: 0.20mm dashed #cbd5e1;
            padding-top: 0.25mm;
            margin-top: 0.10mm;
            margin-bottom: 0.08mm;
        }}
        .tm-line {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 1.45mm;
            line-height: 1.22;
        }}
        .tm-lbl {{
            font-weight: 800;
        }}
        .tm-num {{
            font-weight: 800;
            letter-spacing: 0.01em;
        }}
        .feed-type-line {{
            font-size: 1.45mm;
            font-weight: 700;
            line-height: 1.22;
            white-space: nowrap;
        }}
        .feed-type-line .lbl {{
            font-weight: 800;
        }}'''

new_css_block = '''        .tm-dual-grid {{
            display: flex;
            flex-direction: column;
            gap: 0.22mm;
            border-top: 0.18mm dashed #94a3b8;
            border-bottom: 0.18mm dashed #94a3b8;
            padding: 0.35mm 0;
            margin: 0.35mm 0 0.40mm 0;
        }}
        .tm-line {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 1.45mm;
            line-height: 1.22;
        }}
        .tm-lbl {{
            font-weight: 800;
        }}
        .tm-num {{
            font-weight: 800;
            letter-spacing: 0.01em;
        }}
        .feed-type-box {{
            display: flex;
            flex-direction: column;
            gap: 0.18mm;
            font-size: 1.62mm;
            line-height: 1.28;
            text-align: left;
        }}
        .feed-type-box .feed-lbl {{
            font-weight: 800;
        }}
        .feed-type-box .feed-val {{
            font-weight: 700;
            letter-spacing: -0.01em;
        }}
        .feed-type-line {{
            font-size: 1.62mm;
            font-weight: 700;
            line-height: 1.28;
        }}
        .feed-type-line .lbl {{
            font-weight: 800;
        }}'''

# Normalize newlines for matching
content_norm = content.replace('\r\n', '\n')
old_css_norm = old_css_block.replace('\r\n', '\n')
new_css_norm = new_css_block.replace('\r\n', '\n')

if old_css_norm in content_norm:
    content_norm = content_norm.replace(old_css_norm, new_css_norm, 1)
    print("Base CSS successfully patched!")
else:
    print("Error: old_css_block not found in content!")
    sys.exit(1)

# 2. Dark card CSS replacement
old_dark_css = '''        #card-dark .tm-line {{ color: #cbd5e1; }}
        #card-dark .tm-lbl {{ color: {neon}; }}
        #card-dark .tm-num {{ color: #fde047; }}
        #card-dark .feed-type-line {{ color: #cbd5e1; }}
        #card-dark .feed-type-line .lbl {{ color: {neon}; }}'''

new_dark_css = '''        #card-dark .tm-dual-grid {{ border-color: rgba(255, 255, 255, 0.22); }}
        #card-dark .tm-line {{ color: #cbd5e1; }}
        #card-dark .tm-lbl {{ color: {neon}; }}
        #card-dark .tm-num {{ color: #fde047; }}
        #card-dark .feed-type-box .feed-lbl {{ color: {neon}; }}
        #card-dark .feed-type-box .feed-val {{ color: #ffffff; }}
        #card-dark .feed-type-line {{ color: #cbd5e1; }}
        #card-dark .feed-type-line .lbl {{ color: {neon}; }}'''

old_dark_norm = old_dark_css.replace('\r\n', '\n')
new_dark_norm = new_dark_css.replace('\r\n', '\n')

if old_dark_norm in content_norm:
    content_norm = content_norm.replace(old_dark_norm, new_dark_norm, 1)
    print("Dark CSS successfully patched!")
else:
    print("Error: old_dark_css not found!")
    sys.exit(1)

# 3. White card CSS replacement
old_white_css = '''        #card-white .tm-line {{ color: #000000 !important; }}
        #card-white .tm-lbl {{ color: #000000 !important; font-weight: 900 !important; }}
        #card-white .tm-num {{ color: #000000 !important; font-weight: 900 !important; }}
        #card-white .feed-type-line {{ color: #000000 !important; font-weight: 700 !important; }}
        #card-white .feed-type-line .lbl {{ color: #000000 !important; font-weight: 900 !important; }}'''

new_white_css = '''        #card-white .tm-dual-grid {{ border-color: #cbd5e1 !important; }}
        #card-white .tm-line {{ color: #000000 !important; }}
        #card-white .tm-lbl {{ color: #000000 !important; font-weight: 900 !important; }}
        #card-white .tm-num {{ color: #000000 !important; font-weight: 900 !important; }}
        #card-white .feed-type-box .feed-lbl {{ color: #000000 !important; font-weight: 900 !important; }}
        #card-white .feed-type-box .feed-val {{ color: #000000 !important; font-weight: 800 !important; }}
        #card-white .feed-type-line {{ color: #000000 !important; font-weight: 700 !important; }}
        #card-white .feed-type-line .lbl {{ color: #000000 !important; font-weight: 900 !important; }}'''

old_white_norm = old_white_css.replace('\r\n', '\n')
new_white_norm = new_white_css.replace('\r\n', '\n')

if old_white_norm in content_norm:
    content_norm = content_norm.replace(old_white_norm, new_white_norm, 1)
    print("White CSS successfully patched!")
else:
    print("Error: old_white_css not found!")
    sys.exit(1)

# 4. HTML replacement (both occurrences)
old_html_feed = '''                                <div class="feed-type-line">
                                    <span class="lbl">사료의 종류와 명칭 / 형태 / 용도 :</span> {feed_type_clean}
                                </div>'''

new_html_feed = '''                                <div class="feed-type-box">
                                    <div class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</div>
                                    <div class="feed-val">{feed_type_clean}</div>
                                </div>'''

old_html_norm = old_html_feed.replace('\r\n', '\n')
new_html_norm = new_html_feed.replace('\r\n', '\n')

count_html = content_norm.count(old_html_norm)
print(f"Found {count_html} occurrences of old_html_feed")
if count_html == 2:
    content_norm = content_norm.replace(old_html_norm, new_html_norm)
    print("Both HTML occurrences successfully patched!")
else:
    print(f"Warning: Expected 2 occurrences, found {count_html}")
    sys.exit(1)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content_norm)

print("Patch applied to scripts/build_all_100ml_tight_labels.py successfully!")

