import sys, csv, time
sys.stdout.reconfigure(encoding='utf-8')
from crawl_hospital_fax_batch import search_fax, normalize_phone

input_csv = r'C:\Users\master\vetacol-landing\2.전국_소동물_및_일반동물병원_DM발송주소록_5545건_20260705.csv'
with open(input_csv, 'r', encoding='utf-8-sig', errors='replace') as f:
    reader = list(csv.DictReader(f))

seoul_rows = [r for r in reader if '서울' in r.get('시도', '')][:10]
for r in seoul_rows:
    name = r.get('병원명/상호')
    sido = r.get('시도')
    sigungu = r.get('시군구')
    norm_p = normalize_phone(r.get('전화번호'), sido)
    fax, st = search_fax(name, sido, sigungu)
    print(f'{name} | 대표: {norm_p} | 팩스: {fax if fax else "없음"} ({st})')
    time.sleep(1)
