import datetime
import subprocess

log_file = r"C:\Users\master\agrolib\obsidian_log.md"
repo_dir = r"C:\Users\master\agrolib"

now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
log_entry = (
    f"\n\n### [{now_str}] 몬스멕타 헤파맥스(수채화 레드) 및 레날디톡스(수채화 블루) 스타일 전면 적용 및 3대 시안 비교 완료\n"
    f"- **수채화(Watercolor) 스타일 구현**: 인위적인 디지털 격자를 걷어내고, 맑고 투명한 물감이 번져나가는 멀티스톱 방사형 워시(Radial Bleed Wash) 및 은은한 오버레이 블렌딩 적용.\n"
    f"- **색상 전면 개편**: 헤파맥스(맑은 루비 카민 레드 #fb7185 / #f43f5e) 및 레날디톡스(청아한 세룰리안 오션 블루 #38bdf8 / #0ea5e9) 확정 반영.\n"
    f"- **전체 시스템 동기화**: 11종 100ml 정품 라벨(HTML, A4 실측 PDF, 롤 PDF, PNG) 및 모던 라벨 전체 일괄 재빌드, 3대 스타일 종합 비교 보드 캡처 완료."
)

with open(log_file, "a", encoding="utf-8") as f:
    f.write(log_entry)

print("Obsidian log appended.")

cmds = [
    ["git", "add", "."],
    ["git", "commit", "-m", "auto-sync: apply watercolor red (hepamax) & watercolor blue (renal detox) to monsmecta labels"],
    ["git", "push"]
]

for cmd in cmds:
    res = subprocess.run(cmd, cwd=repo_dir, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    print(f"Ran {' '.join(cmd)}: code {res.returncode}")
    if res.stdout:
        print(res.stdout.strip())
    if res.stderr:
        print(res.stderr.strip())

