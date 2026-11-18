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
            
    # 하이픈 포맷팅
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

def search_fax(hospital_name, sido, sigungu):
    query = f'"{hospital_name}" {sigungu} 팩스'
    encoded = urllib.parse.quote(query)
    url = f"https://search.daum.net/search?w=tot&q={encoded}"
    
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
    except Exception as e:
        return '', '검색오류'
        
    soup = BeautifulSoup(html, 'html.parser')
    text = soup.get_text(separator=' ')
    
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
            if not found_num.startswith('010'):
                return found_num, '검색추출'
                
    return '', '미발견'

def run_batch_test(limit=30):
    input_csv = r'C:\Users\master\vetacol-landing\2.전국_소동물_및_일반동물병원_DM발송주소록_5545건_20260705.csv'
    output_csv = r'c:\Users\master\monsmecta_landing\hospital_fax_sample_30.csv'
    
    print(f"[*] 원본 파일 로드: {input_csv}")
    with open(input_csv, 'r', encoding='utf-8-sig', errors='replace') as f:
        reader = list(csv.DictReader(f))
        
    print(f"[*] 총 {len(reader)}건 중 상위 {limit}건 테스트 추출 시작...")
    
    results = []
    found_fax_count = 0
    phone_normalized_count = 0
    
    for i, row in enumerate(reader[:limit]):
        name = row.get('병원명/상호', '').strip()
        sido = row.get('시도', '').strip()
        sigungu = row.get('시군구', '').strip()
        address = row.get('통합주소(100%번지수포함)', '').strip() or row.get('도로명주소', '').strip()
        zip_code = row.get('통합우편번호', '').strip()
        raw_phone = row.get('전화번호', '').strip()
        
        norm_phone = normalize_phone(raw_phone, sido)
        if norm_phone:
            phone_normalized_count += 1
            
        fax_num, status = search_fax(name, sido, sigungu)
        if fax_num:
            found_fax_count += 1
            print(f"[{i+1}/{limit}] ★ 팩스 발견: {name} -> 팩스: {fax_num} (대표: {norm_phone})")
        else:
            print(f"[{i+1}/{limit}] {name} -> 대표전화: {norm_phone or '없음'} (팩스 미발견)")
            
        results.append({
            '연번': i + 1,
            '병원명': name,
            '시도': sido,
            '시군구': sigungu,
            '우편번호': zip_code,
            '통합주소': address,
            '대표전화': norm_phone,
            '팩스번호': fax_num,
            '상태': status
        })
        time.sleep(1) # 검색 차단 방지
        
    fieldnames = ['연번', '병원명', '시도', '시군구', '우편번호', '통합주소', '대표전화', '팩스번호', '상태']
    with open(output_csv, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
        
    print("\n" + "="*50)
    print(f"[*] 테스트 완료!")
    print(f" - 처리 건수: {limit}건")
    print(f" - 대표전화 정규화 성공: {phone_normalized_count}건")
    print(f" - 팩스 번호 발견: {found_fax_count}건")
    print(f" - 결과 저장: {output_csv}")
    print("="*50)

if __name__ == '__main__':
    run_batch_test(30)
