#!/usr/bin/env bash
# AI팀 공용 작업 허브(구글 시트) 429 방지 점검 스크립트
# - 1단계: Drive 메타데이터(modifiedTime)만 먼저 확인
# - 2단계: 직전 체크포인트와 동일한 경우 본문 조회 없이 즉시 종료 (Sheets Read API 호출 0회)
# - 3단계: 변경된 경우에만 '할 일' 탭 본문을 읽고 상태별 요약 출력 후 체크포인트 갱신
#          (429 등 읽기 실패 시 체크포인트를 갱신하지 않아 다음 주기에 자동 재시도)
#
# 사용법:
#   export AI_HUB_SHEET_ID="<GOOGLE_SHEET_ID>"
#   ./scripts/check_ai_hub.sh              # modifiedTime 비교 후 변경 시에만 조회
#   ./scripts/check_ai_hub.sh --force      # modifiedTime 무시하고 강제 본문 조회
#   ./scripts/check_ai_hub.sh --dry-run    # 변경 여부만 확인 (체크포인트 미갱신)
#
# 환경변수:
#   AI_HUB_SHEET_ID    (필수) 구글 시트 ID
#   AI_HUB_RANGE       (선택) 조회 범위 (기본값: '할 일!A1:F1000')
#   AI_HUB_STATE_FILE  (선택) 체크포인트 파일 경로 (기본값: ~/.cache/ai_hub_last_modified.txt)

set -euo pipefail

SHEET_ID="${AI_HUB_SHEET_ID:-}"
SHEET_RANGE="${AI_HUB_RANGE:-할 일!A1:F1000}"
STATE_FILE="${AI_HUB_STATE_FILE:-$HOME/.cache/ai_hub_last_modified.txt}"

FORCE=false
DRY_RUN=false

for arg in "$@"; do
  case "$arg" in
    --force) FORCE=true ;;
    --dry-run) DRY_RUN=true ;;
    -h|--help)
      sed -n '2,17p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      echo "알 수 없는 옵션: $arg (도움말: --help)" >&2
      exit 1
      ;;
  esac
done

if [[ -z "$SHEET_ID" ]]; then
  echo "ERROR: 필수 환경변수 AI_HUB_SHEET_ID가 설정되지 않았습니다." >&2
  echo "예시: AI_HUB_SHEET_ID=\"<GOOGLE_SHEET_ID>\" ./scripts/check_ai_hub.sh" >&2
  exit 1
fi

for cmd in gdrive gsheets jq; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "필수 CLI 누락: $cmd" >&2
    exit 1
  fi
done

mkdir -p "$(dirname "$STATE_FILE")"

# 1단계: Drive modifiedTime만 선확인 (Sheets Read 할당량 소모 없음)
INFO_JSON="$(gdrive readonly info "$SHEET_ID" --json)"
MOD_TIME="$(printf '%s' "$INFO_JSON" | jq -r '.modifiedTime // empty')"
SHEET_NAME="$(printf '%s' "$INFO_JSON" | jq -r '.name // "AI팀 공용 작업 허브"')"

if [[ -z "$MOD_TIME" ]]; then
  echo "ERROR: modifiedTime을 가져오지 못했습니다. (AI_HUB_SHEET_ID 설정 및 접근 권한을 확인하세요)" >&2
  exit 1
fi

LAST_MOD=""
if [[ -f "$STATE_FILE" ]]; then
  LAST_MOD="$(tr -d '[:space:]' < "$STATE_FILE")"
fi

# 2단계: 동일하면 즉시 스킵
if [[ "$FORCE" == false && -n "$LAST_MOD" && "$MOD_TIME" == "$LAST_MOD" ]]; then
  echo "SKIP: [$SHEET_NAME] 변경 없음 (modifiedTime=$MOD_TIME) — 본문 읽기 생략"
  exit 0
fi

if [[ "$DRY_RUN" == true ]]; then
  echo "CHANGED (dry-run): [$SHEET_NAME] ${LAST_MOD:-<none>} -> $MOD_TIME"
  exit 0
fi

echo "CHANGED: [$SHEET_NAME] ${LAST_MOD:-<none>} -> $MOD_TIME — 본문 조회 실행"

# 3단계: 본문 조회 (실패 시 체크포인트 미갱신)
BODY_ERR="$(mktemp)"
trap 'rm -f "$BODY_ERR"' EXIT

if ! ROWS_JSON="$(gsheets readonly read "$SHEET_ID" "$SHEET_RANGE" --json 2>"$BODY_ERR")"; then
  if grep -qiE '429|rateLimitExceeded|RESOURCE_EXHAUSTED|quota' "$BODY_ERR"; then
    echo "RATE_LIMIT (429): Sheets 읽기 한도 초과 — 체크포인트 유지($LAST_MOD), 다음 주기에 재시도하세요." >&2
  else
    echo "ERROR: 시트 본문 조회 실패 — 체크포인트 유지($LAST_MOD)" >&2
    cat "$BODY_ERR" >&2
  fi
  exit 2
fi

# 상태별 요약 출력 (헤더 1행 제외)
printf '%s' "$ROWS_JSON" | jq -r '
  if type != "array" or length <= 1 then
    "등록된 업무 행이 없습니다."
  else
    (.[1:] | map({
      id: (.[0] // ""),
      task: (.[1] // ""),
      owner: (.[2] // ""),
      status: (.[3] // ""),
      result: (.[4] // ""),
      updated: (.[5] // "")
    }) | map(select(.id != "" or .task != ""))) as $rows
    | ($rows | group_by(.status) | map({key: .[0].status, value: length}) | from_entries) as $counts
    | "=== 상태 요약 (총 \($rows | length)건) ===",
      "승인대기: \($counts["승인대기"] // 0) | 대기: \($counts["대기"] // 0) | 진행중: \($counts["진행중"] // 0) | 완료: \($counts["완료"] // 0) | 취소: \($counts["취소"] // 0)",
      "",
      (
        ["승인대기", "대기", "진행중"]
        | map(. as $st |
            ($rows | map(select(.status == $st))) as $items |
            if ($items | length) > 0 then
              "[\($st)]",
              ($items[] | "- \(.id) | \(.owner) | \(.task) (\(.updated))")
            else
              empty
            end
          )
        | .[]
      )
  end
'

# 성공적으로 읽은 경우에만 체크포인트 갱신
printf '%s\n' "$MOD_TIME" > "$STATE_FILE"
echo "CHECKPOINT UPDATED: $STATE_FILE ($MOD_TIME)"
