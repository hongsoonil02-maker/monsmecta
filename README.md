# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.

## Operations Script: `scripts/check_ai_hub.sh`

Google Sheets 429(Quota) 오류를 방지하기 위해 Drive `modifiedTime`을 먼저 비교하고, 변경이 있을 때만 시트 본문을 조회하는 점검 스크립트입니다.

- 필수 CLI: `gdrive`, `gsheets`, `jq`
- 필수 환경변수: `AI_HUB_SHEET_ID` (구글 시트 ID — public 저장소 보호를 위해 코드에 하드코딩하지 않음)
- 선택 환경변수:
  - `AI_HUB_RANGE` (기본값: `할 일!A1:F1000`)
  - `AI_HUB_STATE_FILE` (기본값: `~/.cache/ai_hub_last_modified.txt`)

```bash
export AI_HUB_SHEET_ID="<GOOGLE_SHEET_ID>"
./scripts/check_ai_hub.sh            # 변경 시에만 시트 조회
./scripts/check_ai_hub.sh --dry-run  # 변경 여부만 확인 (체크포인트 미갱신)
./scripts/check_ai_hub.sh --force    # 변경 여부와 무관하게 강제 조회
```
