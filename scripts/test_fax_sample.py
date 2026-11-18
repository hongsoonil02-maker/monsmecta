import sys, os, csv, re, time, urllib.parse, urllib.request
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
            
    # 하이픈 포맷팅
    if s.startswith('02'):
        if len(s) == 9: return f"{s[:2]}-{s[2:5]}-{s[5:]}"
        if len(s) == 10: return f"{s[:2]}-{s[2:6]}-{s[6:]}"
    elif s.startswith('010') and len(s) == 11:
        return f"{s[:3]}-{s[3:7]}-{s[7:]}"
    else:
        if len(s) == 10: return f"{s[:3]}-{s[3:6]}-{s[6:]}"
        if len(s) == 11: return f"{s[:3]}-{s[3:7]}-{s[7:]}"
        if len(s) == 12: return f"{s[:4]}-{s[4:8]}-{s[8:]}"
    return s

def search_fax(hospital_name, sido, sigungu):
    query = f"{hospital_name} {sigungu} 팩스"
    encoded = urllib.parse.quote(query)
    url = f"https://search.daum.net/search?w=tot&q={encoded}"
    
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
    except Exception as e:
        return None, f"검색오류: {e}"
        
    soup = BeautifulSoup(html, 'html.parser')
    text = soup.get_text(separator=' ')
    
    # 팩스 번호 정규식 탐색
    # 패턴 1: 팩스, FAX 뒤에 오는 전화번호
    fax_patterns = [
        r'(?:팩스|FAX|fax|Fax|F\.)\s*[:\.]?\s*([0-9]{2,4}[-\s\.)][0-9]{3,4}[-\s][0-9]{4})',
        r'([0-9]{2,4}[-\s\.)][0-9]{3,4}[-\s][0-9]{4})\s*[\(\[]?(?:팩스|FAX|fax)[\)\]]?',
        r'(?:F\s*:\s*)([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})'
    ]
    
    for pat in fax_patterns:
        match = re.search(pat, text, re.IGNORECASE)
        if match:
            found_num = match.group(1).replace(' ', '-').replace('.', '-').replace(')', '-')
            found_num = re.sub(r'-+', '-', found_num).strip('-')
            # 010 (휴대폰) 제외
            if not found_num.startswith('010'):
                return found_num, "Daum통합검색"
                
    return None, "미발견"

if __name__ == '__main__':
    # 1. 파일 경로 확인
    csv_path = r'C:\Users\master\vetacol-landing\2.전국_소동물_및_일반동물병원_DM발송주소록_5545건_20260705.csv'
    print(f"[*] 원본 파일 확인: {csv_path}")
    
    with open(csv_path, 'r', encoding='utf-8-sig', errors='replace') as f:
        reader = list(csv.DictReader(f))
        
    print(f"[*] 총 병원 수: {len(reader)}건")
    print("[*] 상위 5개 병원 샘플 테스트 시작...\n")
    
    for i, row in enumerate(reader[:5]):
        name = row.get('병원명/상호', '').strip()
        sido = row.get('시도', '').strip()
        sigungu = row.get('시군구', '').strip()
        raw_phone = row.get('전화번호', '').strip()
        norm_phone = normalize_phone(raw_phone, sido)
        
        fax, source = search_fax(name, sido, sigungu)
        print(f"[{i+1}] {name} ({sido} {sigungu})")
        print(f"    - 대표전화: {norm_phone} (원본: {raw_phone})")
        print(f"    - 팩스번호: {fax if fax else '없음'} [출처: {source}]")
        time.sleep(1)
