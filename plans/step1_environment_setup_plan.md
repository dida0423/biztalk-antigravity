# STEP 1. 환경 준비 실행 계획 (Plan)

- **작성일**: 2026-12-28
- **대상 단계**: `PRD_업무말투변환기.md` > `8. 단계별 구현 순서` > `STEP 1. 환경 준비`
- **상태**: 완료 (2026-12-28)

---

## 1. 사전 점검 결과

| 항목 | 현재 상태 | 비고 |
|------|-----------|------|
| GitHub 레포지토리 | 완료 | `origin`: `https://github.com/dida0423/biztalk-antigravity.git` |
| `.env` 파일 | 존재 확인 | 보안 규칙상 내용 조회·출력·수정 금지 |
| Python 환경 | `Python 3.15.3` | `uv` 미설치 → `python -m venv .venv` 사용 |
| `.gitignore` | `.env`만 포함 | `.venv/`, `__pycache__/` 등 추가 필요 |
| 디렉토리 구조 | 미생성 | `backend/`, `frontend/` 하위 폴더 생성 필요 |
| `requirements.txt` / `.venv` | 미생성 | 최신 버전 설치 및 명세 필요 |

---

## 2. 실행 단계

1. **디렉토리 구조 생성**
   - `backend/routers/`, `backend/services/`, `backend/prompts/`, `backend/models/`
   - `frontend/css/`, `frontend/js/`
2. **`.gitignore` 업데이트**
   - 포함 항목: `.env`, `.venv/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/`
3. **가상환경(`.venv`) 생성**
   - 명령어: `python -m venv .venv`
4. **패키지 최신 버전 설치 (`.venv` 내부)**
   - PyPI 기준 확인된 최신 버전:

     | 패키지 | 최신 버전 | 비고 |
     |--------|-----------|------|
     | `fastapi` | `0.169.1` | 웹 API 프레임워크 |
     | `uvicorn` | `0.58.0` | ASGI 서버 (`uvicorn[standard]` 또는 `uvicorn`) |
     | `langchain` | `1.7.1` | LLM 오케스트레이션 |
     | `langchain-upstage` | `0.7.7` | Upstage `solar-pro4` 연동 |
     | `python-dotenv` | `1.2.5` | `.env` 환경 변수 로드 |
     | `pydantic` | `2.14.4` | 요청/응답 스키마 검증 |

5. **`backend/requirements.txt` 작성**
   - 위 최신 버전(`==` 또는 호환 버전)을 `backend/requirements.txt`에 명시하고 설치 검증
6. **문서 최신화 (`PRD_업무말투변환기.md`)**
   - `2. 완료 체크리스트` 중 `.env` / `.gitignore` 관련 항목 체크
   - `8. 단계별 구현 순서` 중 `STEP 1. 환경 준비` 완료 체크(`[x]`)

---

## 3. 검증 기준

- `backend/`, `frontend/` 하위 디렉토리가 PRD 구조대로 존재하는지 확인
- `.gitignore`에 `.env` 및 `.venv/`가 포함되어 있는지 확인 (`git status` 상 `.env`, `.venv/` 미노출)
- `.venv\Scripts\python.exe -m pip list`로 모든 필수 패키지 설치 및 버전 확인
- `backend/requirements.txt`에 최신 버전이 정확히 기록되었는지 확인
