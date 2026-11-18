import datetime
import subprocess

log_file = r'C:\Users\master\agrolib\obsidian_log.md'
now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
log_entry = f'''
- **[{now}] [Monsmecta Closed Popup Barrier & Restricted Section Complete Removal]**: 
  - 사이트 첫 방문 시 화면 전체를 가로막던 폐쇄형 B2B 팝업 모달(GeneralNoticeModal) 및 본문 내 비공개 영역(VetRestrictedSection) 전면 삭제 완료.
  - 일반 반려인, 카페 제휴 회원 및 신규 방문자가 어떠한 차단 팝업이나 심리적 장벽 없이 브랜드 및 제품 정보를 열람할 수 있도록 개선 완료 및 프로덕션 배포.
'''

with open(log_file, 'a', encoding='utf-8') as f:
    f.write(log_entry)

# Ensure rebase first to avoid conflicts
subprocess.run('git pull --rebase', cwd=r'C:\Users\master\agrolib', shell=True, capture_output=True, text=True)

cmd = 'git add . && git commit -m "auto-sync: dev log update - remove closed b2b popup barrier and restricted section" && git push'
p = subprocess.run(cmd, cwd=r'C:\Users\master\agrolib', shell=True, capture_output=True, text=True)
print('Git sync returncode:', p.returncode)
print('Git sync stdout:', p.stdout)
if p.stderr:
    print('Git sync stderr:', p.stderr)
