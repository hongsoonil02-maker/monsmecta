import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

file_path = 'scripts/build_all_100ml_tight_labels.py'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

content_norm = content.replace('\r\n', '\n')

# 1. Update Raw Materials in Python
old_raw_mat = '''    # 3. Raw materials
    raw_mat_parts = []
    raw_materials = p.get("raw_mat_lines", p.get("raw_materials", []))
    for line in raw_materials:
        raw_mat_parts.append(f'<span>{line}</span>')
    raw_mat_html = '\\n                                    '.join(raw_mat_parts)'''

new_raw_mat = '''    # 3. Raw materials
    raw_materials = p.get("raw_mat_lines", p.get("raw_materials", []))
    if p["id"] == "hepamax":
        raw_materials = [
            "바실러스 서브틸리스, 비타민A, 아세트산나트륨,",
            "프로피온산나트륨, 포도당, 몬모릴로나이트,",
            "타우린, D-소르비톨, L-라이신, 메티오닌, 정제수"
        ]
    elif p["id"] == "jointcare":
        raw_materials = [
            "바실러스 서브틸리스, 식이유황(MSM),",
            "그린립 머슬 추출물, 보스웰리아,",
            "콘드로이친, 오메가3, 정제수"
        ]
    raw_mat_parts = []
    for line in raw_materials:
        raw_mat_parts.append(f'<span>{line}</span>')
    raw_mat_html = '\\n                                    '.join(raw_mat_parts)'''

if old_raw_mat in content_norm:
    content_norm = content_norm.replace(old_raw_mat, new_raw_mat, 1)
    print("Raw materials python logic patched!")
else:
    print("Error: old_raw_mat not found!")
    sys.exit(1)

# 2. Update CSS for legal panel and uniform spacing
old_css_panel = '''        /* ---------------- 우측 법정 고시 패널 (여백 균형 배분 & 가독성 극대화) ---------------- */
        .legal-panel {{
            height: 100%;
            padding: 1.50mm 0.85mm 1.50mm 0.85mm; /* 상단 1줄 내림 + 하단 1줄 올림 (좌측 상하 여백과 수평 정렬) */
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}

        /* 헤더 */
        .legal-header {{
            display: flex;
            flex-direction: column;
            gap: 0.28mm;
            padding-bottom: 0;
        }}
        .reg-num-line {{
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            line-height: 1.15;
        }}
        .reg-num-label {{
            font-size: 1.70mm;
            font-weight: 800;
            line-height: 1.1;
        }}
        .reg-num-val {{
            font-size: 1.95mm;
            font-weight: 900;
            line-height: 1.1;
        }}
        .tm-dual-grid {{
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
        .feed-type-row {{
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
        }}

        /* 본문 내용 */
        .sec-content {{
            display: flex;
            flex-direction: column;
            gap: 0.40mm;
            margin: 0;
            text-align: left;
        }}'''

new_css_panel = '''        /* ---------------- 우측 법정 고시 패널 (여백 균형 배분 & 일정한 간격 정리) ---------------- */
        .legal-panel {{
            height: 100%;
            padding: 1.35mm 0.85mm 1.35mm 0.85mm;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}

        /* 헤더 (성분등록번호 & 상표출원 번호) */
        .legal-header {{
            display: flex;
            flex-direction: column;
            gap: 0;
            padding-bottom: 0;
        }}
        .reg-num-line {{
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            line-height: 1.15;
            margin-bottom: 0.35mm;
        }}
        .reg-num-label {{
            font-size: 1.70mm;
            font-weight: 800;
            line-height: 1.1;
        }}
        .reg-num-val {{
            font-size: 1.95mm;
            font-weight: 900;
            line-height: 1.1;
        }}
        .tm-dual-grid {{
            display: flex;
            flex-direction: column;
            gap: 0.22mm;
            border-top: 0.18mm dashed #94a3b8;
            border-bottom: 0.18mm dashed #94a3b8;
            padding: 0.32mm 0;
            margin: 0;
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

        /* 본문 내용 (사료의 종류와 명칭 + 성분/원료/대상/효능 일관된 간격) */
        .sec-content {{
            display: flex;
            flex-direction: column;
            gap: 0.55mm;
            margin: 0;
            text-align: left;
        }}
        .feed-type-row {{
            display: flex;
            align-items: baseline;
            font-size: 1.62mm;
            line-height: 1.28;
            text-align: left;
            margin: 0;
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

if old_css_panel in content_norm:
    content_norm = content_norm.replace(old_css_panel, new_css_panel, 1)
    print("Panel CSS successfully patched!")
else:
    print("Error: old_css_panel not found!")
    sys.exit(1)

# 3. Update HTML structure: move feed-type-row into sec-content
old_html_block = '''                            <div class="legal-header">
                                <div class="reg-num-line">
                                    <span class="reg-num-label">사료의 성분등록번호 :</span>
                                    <span class="reg-num-val">{p["reg_no"]}</span>
                                </div>
                                <div class="tm-dual-grid">
                                    <div class="tm-line">
                                        <span class="tm-lbl">🇰🇷 특허청 상표출원</span>
                                        <span class="tm-num">제40-2026-0140274호 (05류/31류)</span>
                                    </div>
                                    <div class="tm-line">
                                        <span class="tm-lbl">🇺🇸 미국 USPTO 출원</span>
                                        <span class="tm-num orbitron">App No. 50/041,096</span>
                                    </div>
                                </div>
                                <div class="feed-type-row">
                                    <span class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</span>
                                    <div class="feed-val-box">
                                        <span class="feed-val-l1">{feed_l1}</span>
                                        <span class="feed-val-l2">{feed_l2}</span>
                                    </div>
                                </div>
                            </div>

                            <div class="sec-content">'''

new_html_block = '''                            <div class="legal-header">
                                <div class="reg-num-line">
                                    <span class="reg-num-label">사료의 성분등록번호 :</span>
                                    <span class="reg-num-val">{p["reg_no"]}</span>
                                </div>
                                <div class="tm-dual-grid">
                                    <div class="tm-line">
                                        <span class="tm-lbl">🇰🇷 특허청 상표출원</span>
                                        <span class="tm-num">제40-2026-0140274호 (05류/31류)</span>
                                    </div>
                                    <div class="tm-line">
                                        <span class="tm-lbl">🇺🇸 미국 USPTO 출원</span>
                                        <span class="tm-num orbitron">App No. 50/041,096</span>
                                    </div>
                                </div>
                            </div>

                            <div class="sec-content">
                                <div class="feed-type-row">
                                    <span class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</span>
                                    <div class="feed-val-box">
                                        <span class="feed-val-l1">{feed_l1}</span>
                                        <span class="feed-val-l2">{feed_l2}</span>
                                    </div>
                                </div>'''

count_html = content_norm.count(old_html_block)
print(f"Found {count_html} occurrences of old_html_block")
if count_html == 2:
    content_norm = content_norm.replace(old_html_block, new_html_block)
    print("Both HTML occurrences successfully patched!")
else:
    print(f"Error: expected 2 occurrences, found {count_html}")
    sys.exit(1)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content_norm)

print("Patch applied to scripts/build_all_100ml_tight_labels.py successfully!")

