import os, sys, csv, re, time, urllib.parse, urllib.request
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def extract_fax_from_html(html):
    # 정규식 패턴
    patterns = [
        r'(?:팩\s*스|FAX|fax|Fax|F\.)\s*[:\.]?\s*([0-9]{2,4}[-\s\.)][0-9]{3,4}[-\s][0-9]{4})',
        r'([0-9]{2,4}[-\s\.)][0-9]{3,4}[-\s][0-9]{4})\s*[\(\[]?(?:팩\s*스|FAX|fax)[\)\]]?',
        r'(?:F\s*:\s*)([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})',
        r'(?:FAX|팩스)\s*([0-9]{8,12})'
    ]
    for pat in patterns:
        m = re.search(pat, html, re.IGNORECASE)
        if m:
            raw_fax = m.group(1).replace(' ', '-').replace('.', '-').replace(')', '-')
            raw_fax = re.sub(r'-+', '-', raw_fax).strip('-')
            if not raw_fax.startswith('010'):
                return raw_fax
    return None

def find_hospital_fax(hospital_name, sigungu=''):
    query = f"{hospital_name} {sigungu}".strip()
    encoded = urllib.parse.quote(query)
    search_url = f"https://search.daum.net/search?w=tot&q={encoded}"
    
    req = urllib.request.Request(search_url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=4) as resp:
            search_html = resp.read().decode('utf-8', errors='ignore')
    except Exception:
        return None, "검색실패"
        
    # 1. 검색 결과 페이지 자체에서 먼저 찾아봄
    fax = extract_fax_from_html(search_html)
    if fax:
        return fax, "포털스니펫"
        
    # 2. 검색 결과에 나온 병원 웹사이트/홈페이지 링크 찾기
    soup = BeautifulSoup(search_html, 'html.parser')
    candidate_urls = []
    
    for a in soup.select('a[href]'):
        href = a['href']
        # Daum 내부 링크, 뉴스, 사전 등 제외하고 실제 외부 사이트/블로그 탐색
        if href.startswith('http') and not any(skip in href for skip in ['daum.net', 'kakao.com', 'search.daum', 'news.v.daum']):
            if any(key in href for key in ['blog.naver.com', 'animal', 'vet', '.co.kr', '.com', '.kr', '.net']):
                if href not in candidate_urls:
                    candidate_urls.append(href)
                    
    # 상위 2개 후보 사이트 푸터 방문
    for site_url in candidate_urls[:2]:
        try:
            site_req = urllib.request.Request(site_url, headers=HEADERS)
            with urllib.request.urlopen(site_req, timeout=4) as site_resp:
                site_html = site_resp.read().decode('utf-8', errors='ignore')
                fax = extract_fax_from_html(site_html)
                if fax:
                    return fax, f"홈페이지({urllib.parse.urlparse(site_url).netloc})"
        except Exception:
            continue
            
    return None, "미발견"

if __name__ == '__main__':
    test_hospitals = [
        ('청담우리동물병원', '강남구'),
        ('이리온동물병원', '강남구'),
        ('해마루이차진료동물병원', '분당구'),
        ('로얄동물메디컬센터', '중랑구'),
        ('넬동물의료센터', '안양시')
    ]
    
    print("[*] 딥 스크래핑(홈페이지 푸터 연계) 테스트 시작...\n")
    for name, gu in test_hospitals:
        fax, src = find_hospital_fax(name, gu)
        print(f"[{name} ({gu})] ➔ 팩스: {fax if fax else '없음'} [출처: {src}]")
        time.sleep(1)
