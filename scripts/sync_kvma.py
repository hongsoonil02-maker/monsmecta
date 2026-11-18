import datetime, subprocess

log_path = r'C:\Users\master\agrolib\obsidian_log.md'
now_str = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

entry = f"""
### [{now_str}] 대한수의사회 공식 등록 동물병원 685건 크로스 체크 및 DB 보강 완수
- **크로스 체크 매칭률 87.7%**: 대한수의사회 등록 동물병원 685건을 기존 5,545개 DB와 교차 검증하여 601건 매칭 성공.
- **연락처 대폭 보강**: 
  1) 공인 휴대폰(010) 번호 **72건 신규 확보** (전체 DB 내 010 번호 총 106건으로 대폭 증가).
  2) 기존 공란이었던 대표유선전화 **160건 추가 보강** (전체 유선전화 3,243건 확보).
- **산출물 갱신**: `전국_동물병원_연락처DB_5545건.xlsx`, `.csv` 전면 업데이트 및 `대한수의사회_크로스체크_결과보고.xlsx` 생성 완료.
"""

with open(log_path, 'a', encoding='utf-8') as f:
    f.write(entry)

cwd = r'C:\Users\master\agrolib'
subprocess.run(['git', 'add', '.'], cwd=cwd, check=True)
subprocess.run(['git', 'commit', '-m', 'auto-sync: KVMA hospital cross check and mobile contact boost (106 mobiles)'], cwd=cwd, check=True)
subprocess.run(['git', 'push'], cwd=cwd, check=True)
print('[*] Agrolib KVMA sync complete!')
