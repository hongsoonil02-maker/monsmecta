import datetime, subprocess

log_path = r'C:\Users\master\agrolib\obsidian_log.md'
now_str = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

entry = f"""
### [{now_str}] 몬스멕타 웹팩스/LMS 발송 원고 수신거부(080) 등록 및 전국 동물병원 DB 92% 수집 달성 (재개 실행)
- **공식 수신거부 번호 고정**: 알리고 정식 등록 080 번호인 `080-881-1289`를 `AGENTS.md` 규칙 및 웹팩스·LMS 원고에 영구 고정 완료.
- **연락처 DB 수집 현황**: 전국 5,545개 동물병원 중 5,110건(92.2%) 수집/정제 완료 확인. 일시적 네트워크 예외 처리 보강 후 잔여 435건(5,111~5,545번) 자동 재개 가동.
"""

with open(log_path, 'a', encoding='utf-8') as f:
    f.write(entry)

cwd = r'C:\Users\master\agrolib'
subprocess.run(['git', 'add', '.'], cwd=cwd, check=True)
subprocess.run(['git', 'commit', '-m', 'auto-sync: update 080 optout and hospital crawler progress (92%)'], cwd=cwd, check=True)
subprocess.run(['git', 'push'], cwd=cwd, check=True)
print('[*] Agrolib synced successfully!')
