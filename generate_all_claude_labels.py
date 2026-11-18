import os, json, re, urllib.parse

with open(r'C:\Users\master\monsmecta_landing\full_lineup_db.json', 'r', encoding='utf-8') as f:
    db = json.load(f)

with open(r'C:\Users\master\monsmecta_landing\product_color_palettes.json', 'r', encoding='utf-8') as f:
    palettes = json.load(f)

with open(r'C:\Users\master\monsmecta_landing\generator_template.py', 'r', encoding='utf-8') as f:
    text = f.read()

start_marker = 'template_head = """'
end_marker = '"""\n\nprint("Template ready!")'
s_idx = text.find(start_marker) + len(start_marker)
e_idx = text.find(end_marker)
template_str = text[s_idx:e_idx]

output_dir = r'C:\Users\master\monsmecta_landing\public\assets\labels'

product_meta = {
    '01_original': {
        'kor_sub': '',
        'en_sub': '',
        'intro_h1_main': '우리 아이 장 건강,',
        'intro_h1_accent': '더 산뜻하게.',
        'intro_desc': '딥그린 아이덴티티는 그대로, 젊은 보호자의 감성으로 새롭게 디자인한 몬스멕타 오리지널 라벨.',
        'ing_head_title': '성분(5가지 복합체)',
        'feed_raw': '바실러스 서브틸리스, 비타민A, 아세트산 나트륨, 프로피온산 나트륨, 포도당, 몬모릴로나이트, 정제수',
        'target_files': ['01_몬스멕타_100ml_좌7_중간7_우3mm.html', '01_monsmecta_original_label_claude.html']
    },
    '02_hepamax': {
        'kor_sub': '헤파맥스',
        'en_sub': 'HEPAMAX',
        'intro_h1_main': '간 기능 보호와 해독,',
        'intro_h1_accent': '골드 앰버의 활력.',
        'intro_desc': '몬스멕타 헤파맥스 - 간세포 보호 및 해독 활성화 특화 포뮬러 (골드 앰버 정체성 컬러).',
        'ing_head_title': '주요 성분량(5대 복합)',
        'feed_raw': '바실러스 서브틸리스, 몬모릴로나이트, 타우린, D-소르비톨, L-라이신, 메티오닌, 비타민A, 포도당, 정제수',
        'target_files': ['02_몬스멕타_헤파맥스_100ml_좌7_중간7_우3mm.html', '02_monsmecta_hepamax_label_claude.html']
    },
    '03_renal': {
        'kor_sub': '레날디톡스',
        'en_sub': 'RENAL DETOX',
        'intro_h1_main': '신장 건강과 요독 배출,',
        'intro_h1_accent': '인디고 바이올렛의 청정함.',
        'intro_desc': '몬스멕타 레날디톡스 - 요소 및 인독실설페이트 흡착 배출 신장 케어 (인디고 바이올렛 정체성 컬러).',
        'ing_head_title': '주요 성분량(5대 복합)',
        'feed_raw': '바실러스 서브틸리스, 몬모릴로나이트, 비피도박테리움 롱검, 비타민A, 비타민D3, 비타민E, 포도당, 정제수',
        'target_files': ['03_몬스멕타_레날디톡스_100ml_좌7_중간7_우3mm.html', '03_monsmecta_renal_label_claude.html']
    },
    '04_cancercare': {
        'kor_sub': '캔서케어',
        'en_sub': 'CANCERCARE',
        'intro_h1_main': '면역 증진과 종양 억제,',
        'intro_h1_accent': '로열 퍼플의 든든한 방패.',
        'intro_desc': '몬스멕타 캔서케어 - 베타글루칸·알리신·설포라판 강력 면역 부스팅 (로열 퍼플 정체성 컬러).',
        'ing_head_title': '주요 성분량(5대 복합)',
        'feed_raw': '바실러스 서브틸리스, 몬모릴로나이트, 베타글루칸, 알리신, 설포라판, 커큐민, 카테킨, AFNC, 정제수',
        'target_files': ['04_몬스멕타_캔서케어_100ml_좌7_중간7_우3mm.html', '04_monsmecta_cancercare_label_claude.html']
    },
    '05_coldzero': {
        'kor_sub': '콜드제로',
        'en_sub': 'COLDZERO',
        'intro_h1_main': '호흡기 점막과 감기 예방,',
        'intro_h1_accent': '시안 아쿠아의 상쾌함.',
        'intro_desc': '몬스멕타 콜드제로 - 쌍화 복합 추출물 및 퀘르세틴 기관지 케어 (시안 아쿠아 정체성 컬러).',
        'ing_head_title': '주요 성분량(5대 복합)',
        'feed_raw': '바실러스 서브틸리스, 몬모릴로나이트, 쌍화복합추출물, 퀘르세틴, 맥문동추출물, 유근피추출물, 정제수',
        'target_files': ['05_몬스멕타_콜드제로_100ml_좌7_중간7_우3mm.html', '05_monsmecta_coldzero_label_claude.html']
    },
    '06_skincare': {
        'kor_sub': '스킨케어',
        'en_sub': 'SKINCARE',
        'intro_h1_main': '피부 장벽과 가려움 완화,',
        'intro_h1_accent': '로즈 핑크의 화사함.',
        'intro_desc': '몬스멕타 스킨케어 - 퀘르세틴·브로멜라인·오메가3 아토피·피부 장벽 보호 (로즈 핑크 정체성 컬러).',
        'ing_head_title': '주요 성분량(5대 복합)',
        'feed_raw': '바실러스 서브틸리스, 몬모릴로나이트, 퀘르세틴, 브로멜라인, 오메가3(EPA/DHA), 히알루론산, 정제수',
        'target_files': ['06_몬스멕타_스킨케어_100ml_좌7_중간7_우3mm.html', '06_monsmecta_skincare_label_claude.html']
    },
    '07_heartcare': {
        'kor_sub': '하트케어',
        'en_sub': 'HEARTCARE',
        'intro_h1_main': '심장 수축력과 혈행 개선,',
        'intro_h1_accent': '크림슨 레드의 활기.',
        'intro_desc': '몬스멕타 하트케어 - 코엔자임 Q10·산사나무 열매·타우린 심혈관 케어 (크림슨 레드 정체성 컬러).',
        'ing_head_title': '주요 성분량(5대 복합)',
        'feed_raw': '바실러스 서브틸리스, 코엔자임 Q10, 산사나무열매추출물, L-카르니틴, 타우린, 오메가3, 정제수',
        'target_files': ['07_몬스멕타_하트케어_100ml_좌7_중간7_우3mm.html', '07_monsmecta_heartcare_label_claude.html']
    },
    '08_jointcare': {
        'kor_sub': '조인트케어',
        'en_sub': 'JOINTCARE',
        'intro_h1_main': '관절 연골과 통증 완화,',
        'intro_h1_accent': '올리브 라임의 탄력.',
        'intro_desc': '몬스멕타 조인트케어 - MSM·초록입홍합·보스웰리아 관절 연골 케어 (올리브 라임 정체성 컬러).',
        'ing_head_title': '주요 성분량(5대 복합)',
        'feed_raw': '바실러스 서브틸리스, 식이유황(MSM), 초록입홍합추출물, 보스웰리아, 콘드로이친, 오메가3, 정제수',
        'target_files': ['08_몬스멕타_조인트케어_100ml_좌7_중간7_우3mm.html', '08_monsmecta_jointcare_label_claude.html']
    },
    '09_powerase': {
        'kor_sub': '파워에이스',
        'en_sub': 'POWERASE',
        'intro_h1_main': '3대 소화 효소와 활력 충전,',
        'intro_h1_accent': '비비드 오렌지의 에너지.',
        'intro_desc': '몬스멕타 파워에이스 - 프로테아제·아밀라제·리파아제 빠른 영양 흡수 (비비드 오렌지 정체성 컬러).',
        'ing_head_title': '주요 성분량(5대 복합)',
        'feed_raw': '바실러스 서브틸리스, 엔도프로테아제, 알파아밀라제, 리파아제, 복합소화효소, 포도당, 정제수',
        'target_files': ['09_몬스멕타_파워에이스_100ml_좌7_중간7_우3mm.html', '09_monsmecta_powerase_label_claude.html']
    },
    '10_probiotics': {
        'kor_sub': '프로바이오틱스',
        'en_sub': 'PROBIOTICS',
        'intro_h1_main': '듀퐁 다니스코 프리미엄 18종,',
        'intro_h1_accent': '바이탈 그린의 생명력.',
        'intro_desc': '몬스멕타 프로바이오틱스 - 세계 3대 유산균 듀퐁 다니스코 특화 포뮬러 (바이탈 그린 정체성 컬러).',
        'ing_head_title': '주요 균주량(5대 복합)',
        'feed_raw': '바실러스 서브틸리스, 듀퐁 다니스코 특화 유산균(18종), 프락토올리고당, 포도당, 정제수',
        'target_files': ['10_몬스멕타_프로바이오틱스_100ml_좌7_중간7_우3mm.html', '10_monsmecta_probiotics_label_claude.html']
    },
    '11_vitaplus': {
        'kor_sub': '비타플러스',
        'en_sub': 'VITAPLUS',
        'intro_h1_main': '필수 비타민 10종과 아미노산,',
        'intro_h1_accent': '골든 옐로우의 영양.',
        'intro_desc': '몬스멕타 비타플러스 - 비타민 A·D3·E 및 메티오닌·아르기닌 영양 보충 (골든 옐로우 정체성 컬러).',
        'ing_head_title': '주요 영양성분(5대 복합)',
        'feed_raw': '바실러스 서브틸리스, 비타민A, 비타민D3, 비타민E, L-메티오닌, L-아르기닌, 복합비타민, 정제수',
        'target_files': ['11_몬스멕타_비타플러스_100ml_좌7_중간7_우3mm.html', '11_monsmecta_vitaplus_label_claude.html']
    }
}

for code, d in db.items():
    meta = product_meta.get(code, {})
    palette = palettes.get(code, palettes['01_original'])
    kor_sub = meta.get('kor_sub', '')
    en_sub = meta.get('en_sub', '')
    
    # Titles & sizing
    if not kor_sub:
        formatted_title = '몬스멕타<span class="tm">™</span>'
        formatted_en = 'MONSMECTA<span class="tm">™</span>'
        title_font_size = '8.4mm'
        title_30_font_size = '7.0mm'
        en_font_size = '3.0mm'
        en_30_font_size = '2.6mm'
        prod_display_name = '몬스멕타'
    else:
        if len(kor_sub) >= 7:
            sub_fs = '0.72em'
            title_font_size = '5.1mm'
            title_30_font_size = '4.0mm'
            en_font_size = '2.1mm'
            en_30_font_size = '1.7mm'
        elif len(kor_sub) >= 5:
            sub_fs = '0.75em'
            title_font_size = '5.4mm'
            title_30_font_size = '4.2mm'
            en_font_size = '2.2mm'
            en_30_font_size = '1.8mm'
        else:
            sub_fs = '0.78em'
            title_font_size = '5.6mm'
            title_30_font_size = '4.4mm'
            en_font_size = '2.3mm'
            en_30_font_size = '1.9mm'
            
        formatted_title = f'몬스멕타<span class="tm">™</span> <span style="font-size:{sub_fs}; letter-spacing:-0.04em;">{kor_sub}</span>'
        formatted_en = f'MONSMECTA<span class="tm">™</span> {en_sub}'
        prod_display_name = f'몬스멕타 {kor_sub}'
        
    # Effects HTML
    eff_count = len(d['effects'])
    eff_font_size = '1.60mm' if eff_count <= 3 else '1.45mm'
    eff_30_font_size = '1.45mm' if eff_count <= 3 else '1.25mm'
        
    eff_lis = []
    for eff_text in d['effects']:
        eff_lis.append(f'<li><i class="ck"></i>{eff_text}</li>')
    effects_html = '\n                        '.join(eff_lis)
    
    # Ingredients HTML
    ing_lis = []
    for ing in d['ingredients']:
        n = ing['num']
        t = ing['title']
        s = ing.get('sub', '')
        ing_lis.append(f'''<li>
                            <span class="no">{n}</span>
                            <div>
                                <div class="m">{t} {s}</div>
                            </div>
                        </li>''')
    ingredients_html = '\n                        '.join(ing_lis)
    
    # Legal effects HTML
    leg_lis = []
    for le in d['legal_effs'][:3]:
        rom = le['roman'].replace('.', '').strip()
        txt = le['text'].strip()
        leg_lis.append(f'<li><span class="r">{rom}</span><span>{txt}</span></li>')
    if not leg_lis:
        leg_lis.append('<li><span class="r">I</span><span>장 관련 질병 및 면역 기능 유지에 도움</span></li>')
        leg_lis.append('<li><span class="r">II</span><span>체내 유익균 활성화 및 건강 증진에 도움</span></li>')
        leg_lis.append('<li><span class="r">III</span><span>장 기능 개선 및 정장 작용에 도움</span></li>')
    legal_effects_html = '\n                        '.join(leg_lis)
    
    final_feed_raw = meta.get('feed_raw', d['feed_raw'])
    
    # Color variables from palette
    c_deep = palette['deep']
    c_deep_2 = palette['deep_2']
    c_deep_3 = palette['deep_3']
    c_emerald = palette['emerald']
    c_mint = palette['mint']
    c_lime = palette['lime']
    c_ink = palette['ink']
    c_dose_bg = palette['dose_bg']
    c_tag = palette['theme_tag']
    
    # Checkmark icon data uri with dynamic deep color
    encoded_deep = urllib.parse.quote(c_deep)
    ck_svg_url = f"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5.2 10.4l3.2 3.2 6.4-7' fill='none' stroke='{encoded_deep}' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E"

    # Replacements dictionary
    repl = {
        '{PAGE_TITLE}': f'{prod_display_name} Label (123mm x 75mm & 101mm x 42mm) - 접착면 포함 실측 인쇄',
        '{STUDIO_BRAND}': f'{prod_display_name.upper()}',
        '{PRODUCT_NAME}': prod_display_name,
        '{INTRO_H1_MAIN}': meta.get('intro_h1_main', f'{prod_display_name},'),
        '{INTRO_H1_ACCENT}': meta.get('intro_h1_accent', '더 건강하게.'),
        '{INTRO_DESC}': meta.get('intro_desc', d['tagline']),
        '{TAGLINE}': d['tagline'] if d['tagline'] else '반려동물 맞춤 포뮬러',
        '{FORMATTED_TITLE}': formatted_title,
        '{FORMATTED_EN}': formatted_en,
        '{TITLE_FONT_SIZE}': title_font_size,
        '{TITLE_30_FONT_SIZE}': title_30_font_size,
        '{EN_FONT_SIZE}': en_font_size,
        '{EN_30_FONT_SIZE}': en_30_font_size,
        '{EFF_FONT_SIZE}': eff_font_size,
        '{EFF_30_FONT_SIZE}': eff_30_font_size,
        '{EFFECTS_HTML}': effects_html,
        '{ING_HEAD_TITLE}': meta.get('ing_head_title', '성분(5가지 복합체)'),
        '{INGREDIENTS_HTML}': ingredients_html,
        '{REG_NUMBER}': d['reg_number'] if d['reg_number'] else '제 XX9UY0145호',
        '{KR_TM}': d['kr_tm'],
        '{US_TM}': d['us_tm'],
        '{FEED_TYPE}': d['feed_type'],
        '{FEED_ING}': d['feed_ing'],
        '{FEED_RAW}': final_feed_raw,
        '{LEGAL_EFFECTS_HTML}': legal_effects_html
    }
    
    # Process CSS Variables
    cur_template = template_str
    cur_template = re.sub(r'--deep:\s*#[0-9a-fA-F]+;', f'--deep: {c_deep};', cur_template)
    cur_template = re.sub(r'--deep-2:\s*#[0-9a-fA-F]+;', f'--deep-2: {c_deep_2};', cur_template)
    cur_template = re.sub(r'--deep-3:\s*#[0-9a-fA-F]+;', f'--deep-3: {c_deep_3};', cur_template)
    cur_template = re.sub(r'--emerald:\s*#[0-9a-fA-F]+;', f'--emerald: {c_emerald};', cur_template)
    cur_template = re.sub(r'--mint:\s*#[0-9a-fA-F]+;', f'--mint: {c_mint};', cur_template)
    cur_template = re.sub(r'--lime:\s*#[0-9a-fA-F]+;', f'--lime: {c_lime};', cur_template)
    cur_template = re.sub(r'--ink:\s*#[0-9a-fA-F]+;', f'--ink: {c_ink};', cur_template)
    cur_template = re.sub(r'--b-dose:\s*#[0-9a-fA-F]+;', f'--b-dose: {c_dose_bg};', cur_template)
    
    # Replace checkmark background URL with matching stroke
    cur_template = re.sub(r'background:\s*var\(--lime\)\s*url\("[^"]+"\)', f'background: var(--lime) url("{ck_svg_url}")', cur_template)
    
    # Replace mascot sizes and position
    cur_template = cur_template.replace('.mascots svg { width: 8.4mm; height: 8.4mm; }', '.mascots svg { width: 7.2mm; height: 7.2mm; }')
    cur_template = cur_template.replace('.mascots { position: absolute; right: 1.6mm; bottom: -1.7mm;', '.mascots { position: absolute; right: 1.0mm; bottom: -1.8mm;')

    # Replace studio tag
    cur_template = cur_template.replace('<span>02 / DEEP GREEN</span>', f'<span>02 / {c_tag}</span>')
    
    # Generate content
    content = cur_template
    for k, v in repl.items():
        content = content.replace(k, str(v))
        
    # Write to target files
    targets = meta.get('target_files', [])
    for t_fname in targets:
        t_path = os.path.join(output_dir, t_fname)
        with open(t_path, 'w', encoding='utf-8') as f_out:
            f_out.write(content)
        print(f"Generated: {t_fname} [{c_tag}]")
        
    if code == '01_original':
        with open(os.path.join(output_dir, 'monsmecta_30ml_modern.html'), 'w', encoding='utf-8') as f30:
            c30 = content.replace('class="mode-white paper-a4 size-100"', 'class="mode-white paper-a4 size-30"')
            c30 = c30.replace("get('size') === '30' ? '30' : '100'", "'30'")
            f30.write(c30)
        with open(os.path.join(output_dir, 'monsmecta_100ml_modern.html'), 'w', encoding='utf-8') as f100:
            f100.write(content)
        print("Updated monsmecta_30ml_modern.html & monsmecta_100ml_modern.html")

print("\nSuccessfully regenerated all 11 product files with their unique color identities!")
