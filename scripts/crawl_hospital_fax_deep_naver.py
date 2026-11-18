import os, sys, csv, re, time, urllib.parse, urllib.request
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def normalize_phone(raw_phone, sido=''):
    if not raw_phone:
        return ''
    s = str(raw_phone).replace('.0', '').strip()
    s = re.sub(r'[^0-9]', '', s)
    if not s:
        return ''
    
    sido_map = {
        '서울': '02', '경기': '031', '인천': '032', '강원': '033',
        '충남': '041', '대전': '042', '충북': '043', '세종': '044',
        '부산': '051', '울산': '052', '대구': '053', '경북': '054',
        '경남': '055', '전남': '061', '광주': '062', '전북': '063', '제주': '064'
    }
    
    if not s.startswith('0'):
        area_code = ''
        for k, v in sido_map.items():
            if k in sido:
                area_code = v
                break
        if area_code and s.startswith(area_code[1:]):
            s = '0' + s
        elif area_code:
            s = area_code + s
        else:
            s = '0' + s
            
    if s.startswith('02'):
        if len(s) == 9: return f"{s[:2]}-{s[2:5]}-{s[5:]}"
        if len(s) == 10: return f"{s[:2]}-{s[2:6]}-{s[6:]}"
    elif s.startswith('010') and len(s) == 11:
        return f"{s[:3]}-{s[3:7]}-{s[7:]}"
    elif s.startswith('070') and len(s) == 11:
        return f"{s[:3]}-{s[3:7]}-{s[7:]}"
    else:
        if len(s) == 9: return f"{s[:3]}-{s[3:5]}-{s[5:]}"
        if len(s) == 10: return f"{s[:3]}-{s[3:6]}-{s[6:]}"
        if len(s) == 11: return f"{s[:3]}-{s[3:7]}-{s[7:]}"
        if len(s) == 12: return f"{s[:4]}-{s[4:8]}-{s[8:]}"
    return s

def extract_fax(text):
    if not text:
        return None
    patterns = [
        r'(?:팩\s*스|FAX|fax|Fax|F)\.?\s*[:\.]?\s*([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})',
        r'([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})\s*[\(\[]?(?:팩\s*스|FAX|fax)[\)\]]?',
        r'(?:F\s*:\s*)([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})',
        r'(?:FAX|팩스)\s*[:\.]?\s*([0-9]{8,12})'
    ]
    for pat in patterns:
        m = re.search(pat, text, re.I)
        if m:
            raw = m.group(1).replace(' ', '-').replace('.', '-').replace(')', '-')
            raw = re.sub(r'-+', '-', raw).strip('-')
            if not raw.startswith('010'):
                return raw
    return None

def find_hospital_fax_naver(hospital_name, sigungu=''):
    q = f'"{hospital_name}" {sigungu}'.strip()
    url = f'https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query={urllib.parse.quote(q)}'
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        html = urllib.request.urlopen(req, timeout=5).read().decode('utf-8', errors='ignore')
    except Exception as e:
        return '', '검색실패'
        
    fax = extract_fax(html)
    if fax:
        return fax, "네이버스니펫"
        
    soup = BeautifulSoup(html, 'html.parser')
    official_sites = []
    for a in soup.select('a[href]'):
        href = a['href']
        if href.startswith('http') and not any(skip in href for skip in ['naver.com', 'me2.do', 'search.naver', 'nid.naver']):
            if any(ext in href for ext in ['.co.kr', '.kr', '.com', '.net', '.org']):
                if not any(p in href for p in ['daum.net', 'google.', 'youtube.', 'instagram.', 'facebook.', 'twitter.', 'tistory.']):
                    if href not in official_sites:
                        official_sites.append(href)
                        
    for site in official_sites[:3]:
        try:
            site_req = urllib.request.Request(site, headers=HEADERS)
            with urllib.request.urlopen(site_req, timeout=4) as site_resp:
                raw_bytes = site_resp.read()
                site_html = raw_bytes.decode('utf-8', errors='ignore')
                fax = extract_fax(site_html)
                if not fax:
                    site_html = raw_bytes.decode('euc-kr', errors='ignore')
                    fax = extract_fax(site_html)
                if fax:
                    return fax, f"홈페이지({urllib.parse.urlparse(site).netloc})"
        except Exception:
            continue
            
    return '', '미발견'

def run_sample_verification(limit=15):
    input_csv = r'C:\Users\master\vetacol-landing\2.전국_소동물_및_일반동물병원_DM발송주소록_5545건_20260705.csv'
    output_csv = r'c:\Users\master\monsmecta_landing\hospital_fax_verified_sample.csv'
    
    with open(input_csv, 'r', encoding='utf-8-sig', errors='replace') as f:
        reader = list(csv.DictReader(f))
        
    # 서울 및 수도권 대형/주요 병원 위주로 15건 샘플링
    sample_rows = [r for r in reader if any(city in r.get('시도', '') for city in ['서울', '경기'])][:limit]
    
    print(f"[*] 수도권 병원 {len(sample_rows)}건 정밀 팩스 수집 테스트 시작...\n")
    results = []
    
    for i, r in enumerate(sample_rows):
        name = r.get('병원명/상호', '').strip()
        sido = r.get('시도', '').strip()
        sigungu = r.get('시군구', '').strip()
        addr = r.get('통합주소(100%번지수포함)', '').strip() or r.get('도로명주소', '').strip()
        zip_code = r.get('통합우편번호', '').strip()
        norm_phone = normalize_phone(r.get('전화번호', ''), sido)
        
        fax_num, source = find_hospital_fax_naver(name, sigungu)
        
        if fax_num:
            print(f"[{i+1}/{limit}] ★ 팩스 확보 성공: {name}")
            print(f"       - 대표: {norm_phone} | 팩스: {fax_num} | 출처: {source}")
        else:
            print(f"[{i+1}/{limit}] {name} (대표: {norm_phone or '누락'}) ➔ 팩스 미발견")
            
        results.append({
            '연번': i + 1,
            '병원명': name,
            '시도': sido,
            '시군구': sigungu,
            '우편번호': zip_code,
            '통합주소': addr,
            '대표전화': norm_phone,
            '팩스번호': fax_num,
            '출처': source
        })
        time.sleep(1.2)
        
    with open(output_csv, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['연번', '병원명', '시도', '시군구', '우편번호', '통합주소', '대표전화', '팩스번호', '출처'])
        writer.writeheader()
        writer.writerows(results)
        
    print("\n" + "="*50)
    print(f"[*] 테스트 완료! 결과 파일: {output_csv}")
    print("="*50)

if __name__ == '__main__':
    run_sample_verification(15)
