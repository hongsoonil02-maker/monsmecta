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

legal_info = {}

for code, fname in products:
    p = os.path.join(labels_dir, fname)
    with open(p, 'r', encoding='utf-8') as f:
        html = f.read()
    
    # 성분등록번호
    m_reg = re.search(r'사료의 성분등록번호\s*:\s*(?:</span>)?\s*<span[^>]*>([^<]+)</span>', html)
    reg_val = m_reg.group(1).strip() if m_reg else '제 XX9UY0145호'
    
    # 등록성분량
    m_fi = re.search(r'등록성분량\s*:\s*(?:</b>)?\s*([^<\n]+)', html)
    fi_val = m_fi.group(1).strip() if m_fi else ''
    
    # 사용원료
    m_fr = re.search(r'사용한 원료의 명칭\s*:\s*(?:</b>)?\s*([^<\n]+)', html)
    fr_val = m_fr.group(1).strip() if m_fr else ''
    
    # 효과 목록
    effects_list = []
    m_effs = re.findall(r'<li><span class="eff-num">([I|V|X\d]+)</span><span>([^<]+)</span></li>', html)
    if not m_effs:
        m_effs = re.findall(r'<li><span class="[^"]*">([I|V|X\d]+)</span>\s*([^<]+)</li>', html)
    for num, txt in m_effs:
        effects_list.append({'num': num.strip(), 'text': txt.strip()})
        
    legal_info[code] = {
        'reg_number': reg_val,
        'feed_ing': fi_val,
        'feed_raw': fr_val,
        'feed_eff': effects_list
    }

with open(r'C:\Users\master\monsmecta_landing\lineup_legal_info.json', 'w', encoding='utf-8') as f:
    json.dump(legal_info, f, ensure_ascii=False, indent=2)

print('Extracted legal info successfully!')
for k, v in legal_info.items():
    print(f"[{k}] reg: {v['reg_number']} | eff_count: {len(v['feed_eff'])}")

