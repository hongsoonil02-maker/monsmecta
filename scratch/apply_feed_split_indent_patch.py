import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

file_path = 'scripts/build_all_100ml_tight_labels.py'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

content_norm = content.replace('\r\n', '\n')

# 1. Update Python variables
old_py = '''    # 6. Feed type
    feed_type_clean = p["feed_type"].replace("l액상l", "(액상)/").replace("l", "/")'''

new_py = '''    # 6. Feed type (2-line split: line 1 up to '보조사료/미생물제/', line 2 starting with '바실러스 서브틸리스(액상)/반려동물' starting under '보')
    feed_type_val = p["feed_type"].replace("l액상l", "(액상)/").replace("l", "/")
    if "보조사료/미생물제/" in feed_type_val:
        feed_l1 = "보조사료/미생물제/"
        feed_l2 = feed_type_val.replace("보조사료/미생물제/", "").strip()
    elif "/" in feed_type_val:
        parts = feed_type_val.split("/")
        feed_l1 = "/".join(parts[:2]) + "/"
        feed_l2 = "/".join(parts[2:])
    else:
        feed_l1 = feed_type_val
        feed_l2 = ""'''

if old_py in content_norm:
    content_norm = content_norm.replace(old_py, new_py, 1)
    print("Python variables successfully patched!")
else:
    print("Error: old_py not found!")
    sys.exit(1)

# 2. Update CSS
old_css = '''        .feed-type-box {{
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

new_css = '''        .feed-type-row {{
            display: flex;
            align-items: baseline;
            font-size: 1.62mm;
            line-height: 1.28;
            text-align: left;
            margin-bottom: 0.10mm;
        }}
        .feed-type-row .feed-lbl {{
            font-weight: 800;
            white-space: nowrap;
            margin-right: 0.35mm;
            flex-shrink: 0;
            letter-spacing: -0.02em;
        }}
        .feed-type-row .feed-val-box {{
            display: flex;
            flex-direction: column;
            gap: 0.12mm;
            flex: 1;
            font-weight: 700;
            line-height: 1.25;
            white-space: nowrap;
            letter-spacing: -0.02em;
        }}'''

if old_css in content_norm:
    content_norm = content_norm.replace(old_css, new_css, 1)
    print("Base CSS successfully patched!")
else:
    print("Error: old_css not found!")
    sys.exit(1)

# 3. Update dark CSS
old_dark = '''        #card-dark .feed-type-box .feed-lbl {{ color: {neon}; }}
        #card-dark .feed-type-box .feed-val {{ color: #ffffff; }}
        #card-dark .feed-type-line {{ color: #cbd5e1; }}
        #card-dark .feed-type-line .lbl {{ color: {neon}; }}'''

new_dark = '''        #card-dark .feed-type-row .feed-lbl {{ color: {neon}; }}
        #card-dark .feed-type-row .feed-val-box {{ color: #ffffff; }}'''

if old_dark in content_norm:
    content_norm = content_norm.replace(old_dark, new_dark, 1)
    print("Dark CSS successfully patched!")
else:
    print("Error: old_dark not found!")
    sys.exit(1)

# 4. Update white CSS
old_white = '''        #card-white .feed-type-box .feed-lbl {{ color: #000000 !important; font-weight: 900 !important; }}
        #card-white .feed-type-box .feed-val {{ color: #000000 !important; font-weight: 800 !important; }}
        #card-white .feed-type-line {{ color: #000000 !important; font-weight: 700 !important; }}
        #card-white .feed-type-line .lbl {{ color: #000000 !important; font-weight: 900 !important; }}'''

new_white = '''        #card-white .feed-type-row .feed-lbl {{ color: #000000 !important; font-weight: 900 !important; }}
        #card-white .feed-type-row .feed-val-box {{ color: #000000 !important; font-weight: 800 !important; }}'''

if old_white in content_norm:
    content_norm = content_norm.replace(old_white, new_white, 1)
    print("White CSS successfully patched!")
else:
    print("Error: old_white not found!")
    sys.exit(1)

# 5. Update HTML (both occurrences)
old_html = '''                                <div class="feed-type-box">
                                    <div class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</div>
                                    <div class="feed-val">{feed_type_clean}</div>
                                </div>'''

new_html = '''                                <div class="feed-type-row">
                                    <span class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</span>
                                    <div class="feed-val-box">
                                        <span class="feed-val-l1">{feed_l1}</span>
                                        <span class="feed-val-l2">{feed_l2}</span>
                                    </div>
                                </div>'''

count_html = content_norm.count(old_html)
print(f"Found {count_html} occurrences of old_html")
if count_html == 2:
    content_norm = content_norm.replace(old_html, new_html)
    print("Both HTML occurrences successfully patched!")
else:
    print(f"Error: expected 2 occurrences, found {count_html}")
    sys.exit(1)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content_norm)

print("Patch applied to scripts/build_all_100ml_tight_labels.py successfully!")

