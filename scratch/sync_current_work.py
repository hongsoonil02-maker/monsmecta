import subprocess
import datetime
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
log_entry = f"""
### [{now_str}] 몬스멕타 100ml 주의사항 3번 둘째 줄 내어쓰기(Hanging Indent) 정렬 개선
- **주의사항 3번 줄맞춤 정밀 교정**: 100ml 라벨 주의사항 3번 줄바꿈 시 둘째 줄 `주시기 바랍니다`가 윗줄의 `제`자(`3) 제품에 대하여...`) 바로 밑에서 정렬되도록 내어쓰기(`padding-left: 1.880mm; text-indent: -1.880mm;`) 적용.
- **전 라인업 및 PDF 동기화**: 11종 전 제품(Youth/Modern) 100ml/30ml 32개 전 케이스 무오버플로우(+0px) 검증 및 인쇄용 3구 PDF, 라벨 뷰어 동기화 완료.
"""

vault_path = r"C:\Users\master\agrolib"
log_path = os.path.join(vault_path, "obsidian_log.md")

try:
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(log_entry)
    print("Obsidian log entry appended successfully.")
except Exception as e:
    print(f"Error appending log: {e}")

try:
    subprocess.run(["git", "add", "."], cwd=vault_path, check=True)
    subprocess.run(["git", "commit", "-m", "auto-sync: dev log update (fix 100ml warning hanging indent to align under '제')"], cwd=vault_path, check=True)
    subprocess.run(["git", "push"], cwd=vault_path, check=True)
    print("Agrolib git sync completed successfully.")
except Exception as e:
    print(f"Git sync error or already clean: {e}")
