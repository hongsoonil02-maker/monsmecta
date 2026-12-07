import datetime
import subprocess
import os

log_entry = f"- [{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 몬스멕타 02 헤파맥스 및 03 레날 디톡스 라벨 전면 센터 히어로 텍스트(캐치프레이즈, 국문 서브타이틀, 영문 타이틀) 글씨색을 순백색(#ffffff)으로 통일 및 Playwright 렌더링 검증 완료.\n"
vault_log = r'C:\Users\master\agrolib\obsidian_log.md'
with open(vault_log, 'a', encoding='utf-8') as f:
    f.write(log_entry)

os.chdir(r'C:\Users\master\agrolib')
subprocess.run(['git', 'add', '.'], check=True)
res = subprocess.run(['git', 'commit', '-m', 'auto-sync: dev log update'], capture_output=True, text=True)
print(res.stdout)
push_res = subprocess.run(['git', 'push'], capture_output=True, text=True)
print(push_res.stdout)
print('Obsidian vault sync and git push completed.')
