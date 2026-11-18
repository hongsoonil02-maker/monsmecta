import os, sys, re, time, urllib.parse, urllib.request
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def clean_phone(p):
    if not p: return ''
    digits = re.sub(r'[^0-9]', '', p)
    if digits.startswith('010') and len(digits) == 11:
        return f"{digits[:3]}-{digits[3:7]}-{digits[7:]}"
    elif digits.startswith('02'):
        if len(digits) == 9: return f"{digits[:2]}-{digits[2:5]}-{digits[5:]}"
        if len(digits) == 10: return f"{digits[:2]}-{digits[2:6]}-{digits[6:]}"
    else:
        if len(digits) == 10: return f"{digits[:3]}-{digits[3:6]}-{digits[6:]}"
        if len(digits) == 11: return f"{digits[:3]}-{digits[3:7]}-{digits[7:]}"
    return p

def extract_contacts(text):
    if not text:
        return None, None
        
    # 1. 팩스 정규식
    fax = None
    fax_patterns = [
        r'(?:팩\s*스|FAX|fax|Fax|F)\.?\s*[:\.]?\s*([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})',
        r'([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})\s*[\(\[]?(?:팩\s*스|FAX|fax)[\)\]]?',
        r'(?:F\s*:\s*)([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})'
    ]
    for pat in fax_patterns:
        m = re.search(pat, text, re.I)
        if m:
            cand = clean_phone(m.group(1))
            # 더미 번호나 관공서/010 제외
            if not cand.startswith('010') and not any(d in cand for d in ['123-456', '000-000', '111-111']):
                fax = cand
                break
                
    # 2. 휴대폰 (010) 정규식
    mobile = None
    mobile_patterns = [
        r'(?:원장|직통|핸드폰|휴대폰|H\.?P\.?|비상|응급|상담|예약|카톡)?\s*[:\.]?\s*(010[-\s]?[0-9]{4}[-\s]?[0-9]{4})'
    ]
    for pat in mobile_patterns:
        m = re.search(pat, text, re.I)
        if m:
            cand = clean_phone(m.group(1))
            if not any(d in cand for d in ['1234-5678', '0000-000', '1111-1111']):
                mobile = cand
                break
                
    return fax, mobile

def search_hospital_contacts(hospital_name, sigungu=''):
    q = f'"{hospital_name}" {sigungu}'.strip()
    url = f'https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query={urllib.parse.quote(q)}'
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        html = urllib.request.urlopen(req, timeout=5).read().decode('utf-8', errors='ignore')
    except Exception as e:
        return None, None, f"검색실패: {e}"
        
    soup = BeautifulSoup(html, 'html.parser')
    page_text = soup.get_text(separator=' ')
    
    fax, mobile = extract_contacts(page_text)
    
    # 공식 사이트나 블로그 링크 탐색
    links = []
    for a in soup.select('a[href]'):
        h = a['href']
        # 관공서(.go.kr), 대형포털 제외
        if h.startswith('http') and not any(skip in h for skip in ['.go.kr', 'search.naver', 'me2.do', 'nid.naver']):
            if any(key in h for key in ['blog.naver.com', '.co.kr', '.com', '.kr']):
                if not any(p in h for p in ['daum.net', 'google.', 'youtube.', 'facebook.', 'instagram.']):
                    if h not in links:
                        links.append(h)
                        
    # 상위 2개 사이트 방문하여 보충
    for l in links[:2]:
        if fax and mobile:
            break
        try:
            r = urllib.request.Request(l, headers=HEADERS)
            with urllib.request.urlopen(r, timeout=4) as site_resp:
                raw = site_resp.read()
                site_txt = raw.decode('utf-8', errors='ignore')
                f_cand, m_cand = extract_contacts(site_txt)
                if not fax and f_cand: fax = f_cand
                if not mobile and m_cand: mobile = m_cand
        except Exception:
            continue
            
    source = "네이버+공식채널" if (fax or mobile) else "미발견"
    return fax, mobile, source

if __name__ == '__main__':
    test_targets = [
        ('하남 사랑동물병원', '하남시'),
        ('24시 청담우리 동물병원', '강남구'),
        ('해마루이차진료동물병원', '분당구'),
        ('로얄동물메디컬센터', '중랑구'),
        ('넬동물의료센터', '안양시')
    ]
    
    print("[*] 팩스 및 원장/원내 휴대폰(010) 동시 수집 테스트 시작...\n")
    for name, gu in test_targets:
        f, m, src = search_hospital_contacts(name, gu)
        print(f"[{name} ({gu})]")
        print(f"    - 팩스번호 : {f or '없음'}")
        print(f"    - 휴대폰(010): {m or '없음'}")
        print(f"    - 탐색결과 : {src}\n")
        time.sleep(1.2)
