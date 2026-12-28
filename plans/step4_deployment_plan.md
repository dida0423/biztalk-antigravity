# STEP 4. 배포 실행 계획 (Plan)

- **작성일**: 2026-12-28
- **대상 단계**: `PRD_업무말투변환기.md` > `8. 단계별 구현 순서` > `STEP 4. 배포`
- **상태**: 사용자 확인 및 Vercel 배포 대기 중

---

## 1. 사전 점검 결과

| 항목 | 현재 상태 | 비고 |
|------|-----------|------|
| GitHub 푸시 | 완료 | `git status -s` 기준 변경 사항 없음 (`dida0423/biztalk-antigravity`) |
| `vercel.json` | 준비 완료 | `backend/main.py` (`@vercel/python`) + `frontend/**` (`@vercel/static`) |
| `requirements.txt` / `.vercelignore` | 준비 완료 | 루트 `-r backend/requirements.txt`, 민감/테스트 파일 제외 |
| `frontend/js/app.js` | 준비 완료 | 동일 오리진(`API_BASE = ""`) 사용으로 별도 URL 수정 불필요 |
| Vercel CLI | 미설치 | 로컬에 `vercel` CLI 없음 → Vercel 대시보드(GitHub Import) 방식 권장 |

---

## 2. 배포 및 검증 단계

1. **Vercel 프로젝트 연결 및 배포 (사용자 진행)**
   - [Vercel Dashboard](https://vercel.com/new)에서 `dida0423/biztalk-antigravity` 레포지토리 Import
   - **Framework Preset**: `Other` (루트 `vercel.json` 자동 인식)
   - **Environment Variables**: `UPSTAGE_API_KEY` 등록 (`.env`에 있는 키 값 입력)
   - **Deploy** 클릭 후 생성된 배포 URL (`https://...vercel.app`) 확인

2. **배포 URL 동작 검증 (에이전트 진행)**
   - 사용자가 배포 URL을 전달하면 아래 항목을 직접 검증:
     - `GET <배포_URL>/health` → `200 OK` (`{"status": "ok"}`)
     - `GET <배포_URL>/` → 프론트엔드 정상 접속 확인
     - `POST <배포_URL>/api/convert` 및 실제 UI에서 `solar-pro4` 말투 변환 정상 작동 확인

3. **문서 최신화 (`PRD_업무말투변환기.md`)**
   - `2. 완료 체크리스트`의 배포 4개 항목 체크(`[x]`)
   - `8. 단계별 구현 순서`의 `STEP 4. 배포` 완료 체크(`[x]`)
   - 본 계획서 상태 `완료`로 갱신
