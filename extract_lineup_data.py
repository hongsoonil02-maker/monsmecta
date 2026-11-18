import os, re, json, sys, io
from bs4 import BeautifulSoup

labels_dir = r'C:\Users\master\monsmecta_landing\public\assets\labels'
products = [
    ('01_original', '01_몬스멕타_100ml_좌7_중간7_우3mm.html'),
    ('02_hepamax', '02_몬스멕타_헤파맥스_100ml_좌7_중간7_우3mm.html'),
    ('03_renal', '03_몬스멕타_레날디톡스_100ml_좌7_중간7_우3mm.html'),
    ('04_cancercare', '04_몬스멕타_캔서케어_100ml_좌7_중간7_우3mm.html'),
    ('05_coldzero', '05_몬스멕타_콜드제로_100ml_좌7_중간7_우3mm.html'),
    ('06_skincare', '06_몬스멕타_스킨케어_100ml_좌7_중간7_우3mm.html'),
    ('07_heartcare', '07_몬스멕타_하트케어_100ml_좌7_중간7_우3mm.html'),
    ('08_jointcare', '08_몬스멕타_조인트케어_100ml_좌7_중간7_우3mm.html'),
    ('09_powerase', '09_몬스멕타_파워에이스_100ml_좌7_중간7_우3mm.html'),
    ('10_probiotics', '10_몬스멕타_프로바이오틱스_100ml_좌7_중간7_우3mm.html'),
    ('11_vitaplus', '11_몬스멕타_비타플러스_100ml_좌7_중간7_우3mm.html'),
]

parsed_data = {}

for code, fname in products:
    p = os.path.join(labels_dir, fname)
    with open(p, 'r', encoding='utf-8') as f:
        html = f.read()
    
    soup = BeautifulSoup(html, 'html.parser')
    
    # 1. Front Left
    hero_sub = soup.select_one('.hero-subtitle')
    hero_title = soup.select_one('.hero-title')
    hero_en = soup.select_one('.hero-en')
    
    tagline = hero_sub.get_text(strip=True) if hero_sub else ''
    title = hero_title.get_text(strip=True) if hero_title else ''
    en = hero_en.get_text(strip=True) if hero_en else ''
    
    # Effects
    effects = []
    for item in soup.select('.core-effects-box .effect-item'):
        t = item.get_text(separator=' ', strip=True)
        # remove bullet symbol
        t = re.sub(r'^[•\-\*]\s*', '', t)
        effects.append(t)
    if not effects:
        for li in soup.select('.core-effects-box li'):
            effects.append(li.get_text(separator=' ', strip=True))
            
    # Ingredients box
    tech_box = soup.select_one('.tech-box-ing')
    ing_items = []
    if tech_box:
        # find p or div tags with numbers like 1), 2)
        for p_tag in tech_box.find_all(['p', 'div']):
            txt = p_tag.get_text(strip=True)
            if re.match(r'^[1-5]\)', txt):
                ing_items.append(txt)
                
    # 2. Back Right
    reg_val = ''
    reg_elem = soup.select_one('.reg-value, .reg-number-col, .reg-number')
    if reg_elem:
        reg_val = reg_elem.get_text(strip=True)
    else:
        m = re.search(r'사료의 성분등록번호\s*:\s*([^<\n]+)', html)
        if m: reg_val = m.group(1).strip()
        
    # tm info
    kr_tm = ''
    us_tm = ''
    m_kr = re.search(r'제\s*40-2026-[0-9]+호[^<\n]*', html)
    if m_kr: kr_tm = m_kr.group(0).strip()
    m_us = re.search(r'App\s*No\.\s*[0-9/,\.]+', html)
    if m_us: us_tm = m_us.group(0).strip()
    
    # feed info table
    feed_type = ''
    m_ft = re.search(r'사료의 종류와 명칭[^:]*:\s*([^<\n]+)', html)
    if m_ft: feed_type = m_ft.group(1).strip()
    
    feed_ing = ''
    m_fi = re.search(r'등록성분량\s*:\s*([^<\n]+)', html)
    if m_fi: feed_ing = m_fi.group(1).strip()
    
    feed_raw = ''
    m_fr = re.search(r'사용한 원료의 명칭\s*:\s*([^<\n]+)', html)
    if m_fr: feed_raw = m_fr.group(1).strip()
    
    feed_eff = []
    m_fe = re.findall(r'(?:[I|V|X]+\.|\d+\.)\s*([^<\n]+)', html)
    # clean up effects
    for fe in m_fe:
        if any(k in fe for k in ['질병', '저항력', '면역', '개선', '건강', '도움', '요독', '종양', '호흡기', '피부', '관절', '활력', '유산균', '영양']):
            feed_eff.append(fe.strip())
            
    parsed_data[code] = {
        'code': code,
        'fname': fname,
        'tagline': tagline,
        'title': title,
        'en': en,
        'effects': effects,
        'ingredients': ing_items,
        'reg_number': reg_val,
        'kr_tm': kr_tm,
        'us_tm': us_tm,
        'feed_type': feed_type,
        'feed_ing': feed_ing,
        'feed_raw': feed_raw,
        'feed_eff': feed_eff
    }

with open(r'C:\Users\master\monsmecta_landing\parsed_lineup.json', 'w', encoding='utf-8') as f:
    json.dump(parsed_data, f, ensure_ascii=False, indent=2)

print('Parsed all 11 products successfully!')

