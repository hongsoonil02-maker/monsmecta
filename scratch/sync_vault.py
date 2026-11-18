import datetime
import subprocess
import os
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

log_path = r"C:\Users\master\agrolib\obsidian_log.md"
repo_dir = r"C:\Users\master\agrolib"

now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
log_entry = f"\n- **[{now_str}] 몬스멕타 100ml 정품 라벨 배면 여백 균일화 및 헤파맥스 원료 3줄 정리**: 배면 법정 고시란 전체의 상하 줄간격과 박스 섹션 간격을 일정한 리듬으로 재조정하고, 헤파맥스의 '사용한 원료의 명칭' 중 '포도당, 몬모릴로나이트'를 2번째 줄로 이동하여 4줄에서 3줄로 깔끔하게 정리 완료 (11종 전 라인업 오버플로우 0px 및 A4/롤 PDF 동기화)."

# 1. Append log
with open(log_path, "a", encoding="utf-8") as f:
    f.write(log_entry)

print("Obsidian log appended successfully!")

# 2. Git sync
subprocess.run(["git", "add", "."], cwd=repo_dir, check=True)
commit_res = subprocess.run(["git", "commit", "-m", "auto-sync: update uniform spacing and hepamax 3-line raw materials"], cwd=repo_dir, capture_output=True, text=True)
print("Git commit output:", commit_res.stdout)

push_res = subprocess.run(["git", "push"], cwd=repo_dir, capture_output=True, text=True)
print("Git push output:", push_res.stdout, push_res.stderr)
