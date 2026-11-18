import datetime
import subprocess

log_file = r"C:\Users\master\agrolib\obsidian_log.md"
repo_dir = r"C:\Users\master\agrolib"

now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
log_entry = (
    f"\n\n### [{now_str}] 몬스멕타 헤파맥스(오렌지) 및 레날 디톡스(블루) 원래 시그니처 색상 복원 및 전체 재빌드 완료\n"
    f"- **색상 원복**: 사용자 요청에 따라 헤파맥스는 시그니처 딥 오렌지(#ea580c / #fb923c), 레날 디톡스는 시그니처 딥 블루(#3b82f6 / #2563eb)로 완벽 복원.\n"
    f"- **정합성 유지**: 사료명칭 2줄 정렬('보'자 직하단 일치), 헤파맥스 원료 3줄 정리, 용법용량 들여쓰기, 특허청 상표출원 점선 구분, 균등 여백(4mm) 및 오버플로우 0px 모두 온전히 유지.\n"
    f"- **전체 동기화**: 11종 100ml 정품 라벨(HTML, A4 실측 PDF, 롤 PDF, PNG), 모던 라벨 전체 일괄 재빌드 및 바탕화면 출력 폴더 동기화 완료."
)

with open(log_file, "a", encoding="utf-8") as f:
    f.write(log_entry)

print("Obsidian log appended.")

cmds = [
    ["git", "add", "."],
    ["git", "commit", "-m", "auto-sync: restore original orange (hepamax) & blue (renal detox) colors for monsmecta labels"],
    ["git", "push"]
]

for cmd in cmds:
    res = subprocess.run(cmd, cwd=repo_dir, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    print(f"Ran {' '.join(cmd)}: code {res.returncode}")
    if res.stdout:
        print(res.stdout.strip())
    if res.stderr:
        print(res.stderr.strip())

