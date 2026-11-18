import datetime
import subprocess

log_file = r"C:\Users\master\agrolib\obsidian_log.md"
repo_dir = r"C:\Users\master\agrolib"

now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
log_entry = (
    f"\n\n### [{now_str}] 몬스멕타 100ml 정품 라벨 전 제품 법정고시란 정밀 튜닝 및 색상 확정 세션 종료\n"
    f"- **작업 완료 사항**: 사료의 종류/명칭 2줄 정렬('보'자 직하단 수직 일치), 헤파맥스 원료 3줄 정리, 용법용량 들여쓰기('- 증상에 따라 조절 가능'), 상표출원 점선 분리, 4mm 균등 여백 배분(오버플로우 0px), 헤파맥스(오렌지) 및 레날 디톡스(블루) 시그니처 색상 복원 및 11종 전체 A4/롤 PDF 일괄 빌드 완료.\n"
    f"- **세션 상태**: 오늘 개발 세션 정상 완료 및 안전 저장."
)

with open(log_file, "a", encoding="utf-8") as f:
    f.write(log_entry)

print("Obsidian log appended.")

cmds = [
    ["git", "add", "."],
    ["git", "commit", "-m", "auto-sync: wrap up session - monsmecta 100ml labels finalization"],
    ["git", "push"]
]

for cmd in cmds:
    res = subprocess.run(cmd, cwd=repo_dir, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    if res.stdout:
        print(res.stdout.strip())

