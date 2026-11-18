import datetime
import subprocess
import os

log_file = r"C:\Users\master\agrolib\obsidian_log.md"
repo_dir = r"C:\Users\master\agrolib"

now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
log_entry = (
    f"\n\n### [{now_str}] 몬스멕타 100ml 정품 라벨 법정고시란 정렬/여백 균형화 및 라이트 컬러(헤파맥스/레날 디톡스) 전면 적용 완료\n"
    f"- **법정고시란 완벽 정합**: 특허청 상표출원 박스 상하 점선 구별, '사료의 종류와 명칭' 2줄 정렬(1행 '보조사료'의 '보'자 직하단 수직 정렬 xDiff=0.00px), 폰트 크기 1.62mm 통일, 헤파맥스 원료 3줄 정리, 용법용량 들여쓰기 및 섹션 간격(4mm) 균일 배분 (오버플로우 0px).\n"
    f"- **라이트 컬러 전면 빌드**: 헤파맥스(라이트 오렌지/앰버 #fb923c) 및 레날 디톡스(라이트 스카이블루 #38bdf8) 신규 팔레트 반영, 11종 정품 라벨(HTML, A4 실측 PDF, 롤 PDF, PNG) 및 모던 라벨 전체 일괄 재생성 완료."
)

with open(log_file, "a", encoding="utf-8") as f:
    f.write(log_entry)

print("Obsidian log appended.")

# Git sync
cmds = [
    ["git", "add", "."],
    ["git", "commit", "-m", "auto-sync: update monsmecta 100ml labels light colors & statutory panel alignment"],
    ["git", "push"]
]

for cmd in cmds:
    res = subprocess.run(cmd, cwd=repo_dir, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    print(f"Ran {' '.join(cmd)}: code {res.returncode}")
    if res.stdout:
        print(res.stdout.strip())
    if res.stderr:
        print(res.stderr.strip())

