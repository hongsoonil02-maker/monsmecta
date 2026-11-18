import os, sys, csv, re, time, json, urllib.parse, urllib.request
from bs4 import BeautifulSoup
import openpyxl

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

def clean_phone_number(p):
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
        
    fax = None
    fax_patterns = [
        r'(?:팩\s*스|FAX|fax|Fax|F)\.?\s*[:\.]?\s*([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})',
        r'([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})\s*[\(\[]?(?:팩\s*스|FAX|fax)[\)\]]?',
        r'(?:F\s*:\s*)([0-9]{2,4}[-\s][0-9]{3,4}[-\s][0-9]{4})',
        r'(?:FAX|팩스)\s*[:\.]?\s*([0-9]{8,12})'
    ]
    for pat in fax_patterns:
        m = re.search(pat, text, re.I)
        if m:
            cand = clean_phone_number(m.group(1))
            if not cand.startswith('010') and not any(d in cand for d in ['123-456', '000-000', '111-111']):
                fax = cand
                break
                
    mobile = None
    # 인허가 번호 오인 방지: 앞에 숫자나 특수식별자 배제, 휴대폰/원장 관련 키워드 우선
    mobile_patterns = [
        r'(?:원장|직통|핸드폰|휴대폰|H\.?P\.?|비상|응급|상담|예약|카톡)\s*[:\.]?\s*(010[-\s]?[0-9]{4}[-\s]?[0-9]{4})',
        r'(?<![0-9\-])(010-[2-9][0-9]{3}-[0-9]{4})(?![0-9])'
    ]
    for pat in mobile_patterns:
        m = re.search(pat, text, re.I)
        if m:
            cand = clean_phone_number(m.group(1))
            # 더미 및 인허가 연도(2014, 2018 등) 일련번호 오인 필터링
            if not any(d in cand for d in ['1234-5678', '0000-000', '1111-1111', '-2014-0001', '-2008-0001']):
                mobile = cand
                break
                
    return fax, mobile

def search_hospital_web(hospital_name, sigungu=''):
    q = f'"{hospital_name}" {sigungu}'.strip()
    url = f'https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query={urllib.parse.quote(q)}'
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        html = urllib.request.urlopen(req, timeout=4).read().decode('utf-8', errors='ignore')
    except Exception:
        return None, None, '검색오류'
        
    soup = BeautifulSoup(html, 'html.parser')
    page_text = soup.get_text(separator=' ')
    
    fax, mobile = extract_contacts(page_text)
    
    links = []
    for a in soup.select('a[href]'):
        h = a['href']
        if h.startswith('http') and not any(skip in h for skip in ['.go.kr', 'search.naver', 'me2.do', 'nid.naver']):
            if any(key in h for key in ['blog.naver.com', '.co.kr', '.com', '.kr']):
                if not any(p in h for p in ['daum.net', 'google.', 'youtube.', 'facebook.', 'instagram.']):
                    if h not in links:
                        links.append(h)
                        
    for l in links[:2]:
        if fax and mobile:
            break
        try:
            r = urllib.request.Request(l, headers=HEADERS)
            with urllib.request.urlopen(r, timeout=3) as site_resp:
                raw = site_resp.read()
                try:
                    site_txt = raw.decode('utf-8')
                except UnicodeDecodeError:
                    site_txt = raw.decode('euc-kr', errors='ignore')
                f_cand, m_cand = extract_contacts(site_txt)
                if not fax and f_cand: fax = f_cand
                if not mobile and m_cand: mobile = m_cand
        except Exception:
            continue
            
    source = "웹검색/홈페이지" if (fax or mobile) else "미발견"
    return fax, mobile, source

def run_pipeline():
    input_csv = r'C:\Users\master\vetacol-landing\2.전국_소동물_및_일반동물병원_DM발송주소록_5545건_20260705.csv'
    output_base_csv = r'c:\Users\master\monsmecta_landing\전국_동물병원_연락처DB_5545건.csv'
    output_base_xlsx = r'c:\Users\master\monsmecta_landing\전국_동물병원_연락처DB_5545건.xlsx'
    progress_file = r'c:\Users\master\monsmecta_landing\crawl_progress.json'
    
    print(f"[*] 1단계: 원본 5,545건 로드 및 대표전화 100% 정규화 시작...")
    with open(input_csv, 'r', encoding='utf-8-sig', errors='replace') as f:
        rows = list(csv.DictReader(f))
        
    # 체크포인트 로드
    progress = {}
    if os.path.exists(progress_file):
        try:
            with open(progress_file, 'r', encoding='utf-8') as pf:
                progress = json.load(pf)
            print(f"[*] 기존 진행 내역 로드 완료: {len(progress)}건 이미 수집됨")
        except Exception:
            pass

    # 1단계 기본 DB 구축
    records = []
    for i, r in enumerate(rows):
        idx = str(i + 1)
        name = r.get('병원명/상호', '').strip()
        sido = r.get('시도', '').strip()
        sigungu = r.get('시군구', '').strip()
        addr = r.get('통합주소(100%번지수포함)', '').strip() or r.get('도로명주소', '').strip()
        zip_code = r.get('통합우편번호', '').strip()
        norm_phone = normalize_phone(r.get('전화번호', ''), sido)
        
        # 기수집 데이터 연동
        saved = progress.get(idx, {})
        fax = saved.get('fax', '')
        mobile = saved.get('mobile', '')
        source = saved.get('source', '')
        
        records.append({
            '연번': idx,
            '병원명': name,
            '시도': sido,
            '시군구': sigungu,
            '우편번호': zip_code,
            '통합주소': addr,
            '대표유선전화': norm_phone,
            '팩스번호(FAX)': fax,
            '휴대폰(010)': mobile,
            '수집출처': source
        })

    # 기본 정규화 완료 파일 즉시 1차 저장 (CSV & XLSX)
    save_files(records, output_base_csv, output_base_xlsx)
    print(f"[*] 1단계 완료: 대표전화 100% 정규화된 5,545건 파일 생성됨 (CSV / XLSX)")
    
    # 2단계: 백그라운드 팩스/010 탐색 루프 (체크포인트 저장)
    print(f"[*] 2단계: 팩스(FAX) 및 원장/원내 휴대폰(010) 백그라운드 탐색 시작...")
    
    count_updated = 0
    for i, rec in enumerate(records):
        idx = rec['연번']
        if idx in progress:
            continue
            
        name = rec['병원명']
        sigungu = rec['시군구']
        
        try:
            fax, mobile, source = search_hospital_web(name, sigungu)
        except Exception as e:
            fax, mobile, source = None, None, f"오류:{e}"
        
        rec['팩스번호(FAX)'] = fax or ''
        rec['휴대폰(010)'] = mobile or ''
        rec['수집출처'] = source
        
        progress[idx] = {
            'fax': fax or '',
            'mobile': mobile or '',
            'source': source
        }
        count_updated += 1
        
        if fax or mobile:
            print(f"[{idx}/5545] ★ 업데이트: {name} | 팩스: {fax or '-'} | 휴대폰: {mobile or '-'}")
            
        # 10건마다 중간 저장
        if count_updated % 10 == 0:
            with open(progress_file, 'w', encoding='utf-8') as pf:
                json.dump(progress, pf, ensure_ascii=False, indent=2)
            save_files(records, output_base_csv, output_base_xlsx)
            print(f"[*] [저장] 현재 {idx}/5545건 진행 완료...")
            
        time.sleep(1.0)
        
    # 최종 저장
    with open(progress_file, 'w', encoding='utf-8') as pf:
        json.dump(progress, pf, ensure_ascii=False, indent=2)
    save_files(records, output_base_csv, output_base_xlsx)
    print("[*] 전체 5,545건 수집 및 정제 파이프라인 최종 완료!")

def save_files(records, csv_path, xlsx_path):
    fields = ['연번', '병원명', '시도', '시군구', '우편번호', '통합주소', '대표유선전화', '팩스번호(FAX)', '휴대폰(010)', '수집출처']
    with open(csv_path, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)
        
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "전국동물병원_연락처DB"
    ws.append(fields)
    for r in records:
        ws.append([r[k] for k in fields])
    wb.save(xlsx_path)

if __name__ == '__main__':
    run_pipeline()
