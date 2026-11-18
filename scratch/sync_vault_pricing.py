import datetime
import subprocess

log_file = r"C:\Users\master\agrolib\obsidian_log.md"
repo_dir = r"C:\Users\master\agrolib"

now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
log_entry = (
    f"\n\n### [{now_str}] 몬스멕타 B2B 병원 공급가 vs B2C 소비자 권장가격 체계 확정 및 데이터 반영\n"
    f"- **확정 가격표 매핑**: 몬스멕타(공급가 7,700원 / 소비자가 15,000원), 몬스멕타 헤파맥스(공급가 8,800원 / 소비자가 17,000원), 몬스멕타 레날 디톡스(공급가 11,000원 / 소비자가 22,000원).\n"
    f"- **시스템 반영**: `src/data/products.js`에 `supply_price`(B2B 비공개)와 `retail_price`(B2C 공개) 구조로 분리 업데이트 및 빌드 검증 완료."
)

with open(log_file, "a", encoding="utf-8") as f:
    f.write(log_entry)

print("Obsidian log appended.")

cmds = [
    ["git", "add", "."],
    ["git", "commit", "-m", "auto-sync: update confirmed B2B supply & B2C retail pricing in products.js"],
    ["git", "push"]
]

for cmd in cmds:
    res = subprocess.run(cmd, cwd=repo_dir, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    if res.stdout:
        print(res.stdout.strip())

