import os, re, json, sys, io
from bs4 import BeautifulSoup
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

labels_dir = r'C:\Users\master\monsmecta_landing\public\assets\labels'
products = [
    ('01_original', '01_몬스멕타_100ml_좌7_중간7_우3mm.html', '몬스멕타', 'MONSMECTA'),
    ('02_hepamax', '02_몬스멕타_헤파맥스_100ml_좌7_중간7_우3mm.html', '몬스멕타 헤파맥스', 'MONSMECTA HEPAMAX'),
    ('03_renal', '03_몬스멕타_레날디톡스_100ml_좌7_중간7_우3mm.html', '몬스멕타 레날디톡스', 'MONSMECTA RENAL DETOX'),
    ('04_cancercare', '04_몬스멕타_캔서케어_100ml_좌7_중간7_우3mm.html', '몬스멕타 캔서케어', 'MONSMECTA CANCERCARE'),
    ('05_coldzero', '05_몬스멕타_콜드제로_100ml_좌7_중간7_우3mm.html', '몬스멕타 콜드제로', 'MONSMECTA COLDZERO'),
    ('06_skincare', '06_몬스멕타_스킨케어_100ml_좌7_중간7_우3mm.html', '몬스멕타 스킨케어', 'MONSMECTA SKINCARE'),
    ('07_heartcare', '07_몬스멕타_하트케어_100ml_좌7_중간7_우3mm.html', '몬스멕타 하트케어', 'MONSMECTA HEARTCARE'),
    ('08_jointcare', '08_몬스멕타_조인트케어_100ml_좌7_중간7_우3mm.html', '몬스멕타 조인트케어', 'MONSMECTA JOINTCARE'),
    ('09_powerase', '09_몬스멕타_파워에이스_100ml_좌7_중간7_우3mm.html', '몬스멕타 파워에이스', 'MONSMECTA POWERASE'),
    ('10_probiotics', '10_몬스멕타_프로바이오틱스_100ml_좌7_중간7_우3mm.html', '몬스멕타 프로바이오틱스', 'MONSMECTA PROBIOTICS'),
    ('11_vitaplus', '11_몬스멕타_비타플러스_100ml_좌7_중간7_우3mm.html', '몬스멕타 비타플러스', 'MONSMECTA VITAPLUS'),
]

full_db = {}

for code, fname, def_title, def_en in products:
    p = os.path.join(labels_dir, fname)
    with open(p, 'r', encoding='utf-8') as f:
        html = f.read()
    
    soup = BeautifulSoup(html, 'html.parser')
    
    # 1. Front Left
    sub_desc = soup.select_one('.sub-desc, .hero-tag, .tagline')
    tagline = sub_desc.get_text(strip=True) if sub_desc else ''
    
    title_elem = soup.select_one('.main-title, .title')
    title = title_elem.get_text(separator=' ', strip=True) if title_elem else def_title
    title = title.replace('™', '').strip()
    
    en_elem = soup.select_one('.en-title, .en')
    en = en_elem.get_text(separator=' ', strip=True) if en_elem else def_en
    en = en.replace('™', '').strip()
    
    # Front Effects
    effects = []
    for eff in soup.select('.core-effects-box .eff-item, .core-effects-box .fx-item'):
        # extract text without dots or notes
        dot = eff.select_one('.eff-dot, .dot')
        if dot: dot.decompose()
        note = eff.select_one('.eff-note, .note')
        note_txt = f" ({note.get_text(strip=True)})" if note else ""
        if note: note.decompose()
        txt = eff.get_text(strip=True) + note_txt
        txt = re.sub(r'^[•\-\*·\s]+', '', txt).strip()
        if txt and txt not in effects:
            effects.append(txt)
            
    # Front Ingredients (Top 5 for clean layout)
    ing_list = []
    if code == '01_original':
        ing_list = [
            {'num': 1, 'title': '항균 · 항바이러스 작용', 'sub': '- 1-deoxynojirimycin (DNJ) 천연성분 함유<br>· 특허균주 Bacillus subtilis MORI 균주 <i>(Patent No. 201180042602.8)</i>'},
            {'num': 2, 'title': '장 기능 개선 및 정장 작용', 'sub': '<em>- 포도당</em>'},
            {'num': 3, 'title': '상피세포의 회복', 'sub': '<em>- 비타민 A</em>'},
            {'num': 4, 'title': '전해질제', 'sub': '<em>- Sodium acetate, Sodium propionate</em>'},
            {'num': 5, 'title': '연변 및 설사 개선, 독소 제거', 'sub': '<em>- 몬모릴로나이트</em><div class="s">(곰팡이 독소 제거, 면역 증강 및 장 환경 개선에 도움)</div>'}
        ]
    else:
        rows = soup.select('.tech-box-ing .ing-row')
        for i, row in enumerate(rows[:5]):
            nm = row.select_one('.ing-name')
            val = row.select_one('.ing-val')
            if nm:
                nm_txt = nm.get_text(strip=True)
                val_txt = val.get_text(strip=True) if val else ''
                ing_list.append({
                    'num': i + 1,
                    'title': nm_txt,
                    'sub': f'<em>- {val_txt}</em>' if val_txt else ''
                })
                
    # 2. Back Legal Info
    reg_num_elem = soup.select_one('.reg-num-val, .reg-number')
    reg_num = reg_num_elem.get_text(strip=True) if reg_num_elem else '제 XX9UY0145호'
    
    kr_tm = '제40-2026-0140274호 (05류/31류)'
    m_kr = re.search(r'제40-2026-[0-9]+호[^<]*', html)
    if m_kr: kr_tm = m_kr.group(0).strip()
    
    us_tm = 'App No. 50/041,096'
    m_us = re.search(r'App\s*No\.\s*[0-9/,\.]+', html)
    if m_us: us_tm = m_us.group(0).strip()
    
    feed_type_elem = soup.select_one('.feed-type-line')
    if feed_type_elem:
        feed_type = feed_type_elem.get_text(strip=True).replace('사료의 종류와 명칭 / 형태 / 용도 :', '').strip()
    else:
        feed_type = '보조사료/미생물제/바실러스 서브틸리스(액상)/반려동물'
        
    # feed_ing
    feed_ing = '바실러스 서브틸리스 1.0 x 10⁶ cfu/g 이상, 부형제( 정제수 )'
    for row in soup.select('.sec-content .info-row'):
        lbl = row.select_one('.sec-lbl')
        val = row.select_one('.sec-val')
        if lbl and '등록성분량' in lbl.get_text():
            feed_ing = val.get_text(strip=True) if val else feed_ing
            
    # feed_raw
    feed_raw = ''
    mat_box = soup.select_one('.materials-val-box')
    if mat_box:
        feed_raw = mat_box.get_text(separator=' ', strip=True)
    else:
        for row in soup.select('.sec-content .info-row'):
            lbl = row.select_one('.sec-lbl')
            if lbl and '사용한 원료' in lbl.get_text():
                val = row.select_one('.sec-val, .materials-val-box')
                if val: feed_raw = val.get_text(separator=' ', strip=True)
                
    # legal effects (effects-sub-list)
    legal_effs = []
    for li in soup.select('.effects-sub-list li'):
        rom = li.select_one('.roman')
        rom_txt = rom.get_text(strip=True) if rom else ''
        if rom: rom.decompose()
        txt = li.get_text(strip=True)
        legal_effs.append({'roman': rom_txt, 'text': txt})
        
    full_db[code] = {
        'code': code,
        'title': title,
        'en': en,
        'tagline': tagline,
        'effects': effects,
        'ingredients': ing_list,
        'reg_number': reg_num,
        'kr_tm': kr_tm,
        'us_tm': us_tm,
        'feed_type': feed_type,
        'feed_ing': feed_ing,
        'feed_raw': feed_raw,
        'legal_effs': legal_effs
    }

with open(r'C:\Users\master\monsmecta_landing\full_lineup_db.json', 'w', encoding='utf-8') as f:
    json.dump(full_db, f, ensure_ascii=False, indent=2)

print('Saved full_lineup_db.json successfully!')
for k, v in full_db.items():
    print(f"[{k}] {v['title']} ({v['en']}) | Eff: {len(v['effects'])} | Ing: {len(v['ingredients'])} | LegalEff: {len(v['legal_effs'])}")

