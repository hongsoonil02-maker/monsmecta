import os, sys, re, time, urllib.parse, urllib.request
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def extract_fax(text):
    patterns = [
        r'(?:팩\s*스|FAX|fax|Fax|F\.)\s*[:\.]?\s*([0-9]{2,4}[-\s\.)][0-9]{3,4}[-\s][0-9]{4})',
        r'([0-9]{2,4}[-\s\.)][0-9]{3,4}[-\s][0-9]{4})\s*[\(\[]?(?:팩\s*스|FAX|fax)[\)\]]?',
        r'(?:F\s*:\s*)([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})',
        r'(?:FAX|팩스)\s*([0-9]{8,12})'
    ]
    for pat in patterns:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            raw = m.group(1).replace(' ', '-').replace('.', '-').replace(')', '-')
            raw = re.sub(r'-+', '-', raw).strip('-')
            if not raw.startswith('010'):
                return raw
    return None

def find_fax_naver(hospital_name, sigungu=''):
    q = f'"{hospital_name}" {sigungu}'.strip()
    url = f'https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query={urllib.parse.quote(q)}'
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        html = urllib.request.urlopen(req, timeout=5).read().decode('utf-8', errors='ignore')
    except Exception as e:
        return None, f"검색에러: {e}"
        
    # 1. 네이버 스니펫 자체에서 팩스 번호 탐색
    fax = extract_fax(html)
    if fax:
        return fax, "네이버스니펫"
        
    # 2. 공식 홈페이지 링크 추출
    soup = BeautifulSoup(html, 'html.parser')
    official_sites = []
    for a in soup.select('a[href]'):
        href = a['href']
        # 네이버 자체 서비스 및 광고 제외
        if href.startswith('http') and not any(skip in href for skip in ['naver.com', 'me2.do', 'search.naver', 'nid.naver']):
            if any(ext in href for ext in ['.co.kr', '.kr', '.com', '.net', '.org']):
                # 포털이나 카페 제외
                if not any(portal in href for portal in ['daum.net', 'google.', 'youtube.', 'instagram.', 'facebook.', 'twitter.', 'tistory.']):
                    if href not in official_sites:
                        official_sites.append(href)
                        
    # 홈페이지 방문
    for site in official_sites[:2]:
        try:
            site_req = urllib.request.Request(site, headers=HEADERS)
            site_html = urllib.request.urlopen(site_req, timeout=4).read().decode('utf-8', errors='ignore')
            fax = extract_fax(site_html)
            if fax:
                return fax, f"홈페이지({urllib.parse.urlparse(site).netloc})"
        except Exception:
            continue
            
    return None, "미발견"

if __name__ == '__main__':
    test_list = [
        ('24시 청담우리 동물병원', '강남구'),
        ('해마루이차진료동물병원', '분당구'),
        ('로얄동물메디컬센터', '중랑구'),
        ('넬동물의료센터', '안양시'),
        ('잠실ON동물의료센터', '송파구')
    ]
    for name, gu in test_list:
        fax, src = find_fax_naver(name, gu)
        print(f"[{name}] ➔ 팩스: {fax or '없음'} ({src})")
        time.sleep(1.5)
