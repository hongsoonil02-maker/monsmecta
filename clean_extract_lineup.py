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

lineup_db = {}

for code, fname, def_title, def_en in products:
    p = os.path.join(labels_dir, fname)
    with open(p, 'r', encoding='utf-8') as f:
        html = f.read()
    
    soup = BeautifulSoup(html, 'html.parser')
    
    # 1. Front
    sub_desc = soup.select_one('.sub-desc, .hero-tag, .tagline')
    tagline = sub_desc.get_text(strip=True) if sub_desc else ''
    
    title_elem = soup.select_one('.main-title, .title')
    title = title_elem.get_text(separator=' ', strip=True) if title_elem else def_title
    # clean tm
    title = title.replace('™', '').strip()
    
    en_elem = soup.select_one('.en-title, .en')
    en = en_elem.get_text(separator=' ', strip=True) if en_elem else def_en
    en = en.replace('™', '').strip()
    
    # effects
    effects = []
    for eff in soup.select('.core-effects-box .eff-item, .core-effects-box .fx-item, .core-effects-box li'):
        t = eff.get_text(separator=' ', strip=True)
        t = re.sub(r'^[•\-\*·\s]+', '', t)
        if t and t not in effects:
            effects.append(t)
    # If empty, try text search
    if not effects:
        m_eff = re.findall(r'<span class="eff-item">([^<]+)</span>', html)
        effects = [e.replace('<span class="eff-dot"></span>', '').strip() for e in m_eff]
        
    # ingredients
    ing_list = []
    # try .ing-row
    for row in soup.select('.tech-box-ing .ing-row, .ing-list .ing-row'):
        nm = row.select_one('.ing-name')
        val = row.select_one('.ing-val')
        if nm:
            ing_list.append({
                'name': nm.get_text(strip=True),
                'desc': val.get_text(strip=True) if val else ''
            })
    # if empty, try ol/li or p
    if not ing_list:
        for p_elem in soup.select('.tech-box-ing p, .ing ol li'):
            t = p_elem.get_text(separator=' ', strip=True)
            if t:
                ing_list.append({'name': t, 'desc': ''})
                
    # Back legal info
    reg_num = ''
    m_reg = re.search(r'제\s*([0-9A-Z가-힣-]+)호', html)
    # search around '사료의 성분등록번호'
    m_reg2 = re.search(r'사료의 성분등록번호\s*:\s*<[^>]+>([^<]+)<', html)
    if m_reg2:
        reg_num = m_reg2.group(1).strip()
    elif m_reg:
        reg_num = m_reg.group(0).strip()
    else:
        reg_num = '제 XX9UY0145호'
        
    kr_tm = '제40-2026-0140274호 (05류/31류)'
    m_kr = re.search(r'제40-2026-[0-9]+호[^<]*', html)
    if m_kr: kr_tm = m_kr.group(0).strip()
    
    us_tm = 'App No. 50/041,096'
    m_us = re.search(r'App\s*No\.\s*[0-9/,\.]+', html)
    if m_us: us_tm = m_us.group(0).strip()
    
    feed_type = ''
    m_ft = re.search(r'사료의 종류와 명칭[^:]*:\s*<[^>]*>([^<]+)<', html)
    if not m_ft:
        m_ft = re.search(r'사료의 종류와 명칭[^:]*:\s*([^<\n]+)', html)
    if m_ft: feed_type = m_ft.group(1).strip()
    
    feed_ing = ''
    m_fi = re.search(r'등록성분량\s*:\s*<[^>]*>([^<]+)<', html)
    if not m_fi:
        m_fi = re.search(r'등록성분량\s*:\s*([^<\n]+)', html)
    if m_fi: feed_ing = m_fi.group(1).strip()
    
    feed_raw = ''
    m_fr = re.search(r'사용한 원료의 명칭\s*:\s*<[^>]*>([^<]+)<', html)
    if not m_fr:
        m_fr = re.search(r'사용한 원료의 명칭\s*:\s*([^<\n]+)', html)
    if m_fr: feed_raw = m_fr.group(1).strip()
    
    feed_eff = []
    # effects in legal
    for li in soup.select('.legal-effects-list li, .b-effects li'):
        feed_eff.append(li.get_text(separator=' ', strip=True))
    if not feed_eff:
        m_fe = re.findall(r'(?:[I|V|X]+\.|\d+\.)\s*([^<\n]+)', html)
        for fe in m_fe:
            if any(k in fe for k in ['질병', '저항력', '면역', '개선', '건강', '도움', '요독', '종양', '호흡기', '피부', '관절', '활력', '유산균', '영양']):
                clean_fe = re.sub(r'^[I|V|X\d\.\s]+', '', fe).strip()
                if clean_fe not in feed_eff:
                    feed_eff.append(clean_fe)
                    
    lineup_db[code] = {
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
        'feed_eff': feed_eff
    }

with open(r'C:\Users\master\monsmecta_landing\lineup_db_clean.json', 'w', encoding='utf-8') as f:
    json.dump(lineup_db, f, ensure_ascii=False, indent=2)

print('Extracted lineup_db_clean.json successfully!')
for k, v in lineup_db.items():
    print(f"[{k}] {v['title']} ({v['en']}) | Eff: {len(v['effects'])} | Ing: {len(v['ingredients'])}")

