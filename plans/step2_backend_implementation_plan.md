# STEP 2. 백엔드 구현 계획 (Plan)

- **작성일**: 2026-12-28
- **대상 단계**: `PRD_업무말투변환기.md` > `8. 단계별 구현 순서` > `STEP 2. 백엔드 구현`
- **상태**: 완료 (2026-12-28)

---

## 1. 사전 조사 결과 (`langchain-upstage==0.7.7`, `fastapi==0.169.1`)

- `langchain_upstage.ChatUpstage`는 `model="solar-pro4"` 파라미터를 지원하며, 환경 변수 `UPSTAGE_API_KEY`를 자동으로 참조합니다.
- `python-dotenv`의 `load_dotenv()`로 프로젝트 루트의 `.env`를 로드한 뒤 `ChatUpstage(model="solar-pro4")`를 호출합니다.
- FastAPI 기본 설정으로 `/docs`(Swagger UI)가 활성화되며, `CORSMiddleware` 및 `StaticFiles`/`FileResponse`로 정적 프론트엔드(`frontend/index.html`)를 서빙할 수 있습니다.

---

## 2. 구현 대상 파일 및 상세 설계

1. **`backend/models/schemas.py`**
   - `TargetAudience = Literal["boss", "colleague", "client", "team"]`
   - `ConvertRequest`: `text` (공백 제외 1자 이상 검증), `target_audience` (`TargetAudience`)
   - `ConvertResponse`: `converted_text`, `target_audience`, `original_text`

2. **`backend/prompts/templates.py`**
   - 수신 대상 4종(`boss`, `colleague`, `client`, `team`)별 시스템 프롬프트 `PROMPTS` 정의
   - 불필요한 부연 설명 없이 변환된 메시지만 출력하도록 지침 포함

3. **`backend/services/tone_converter.py`**
   - `load_dotenv()`로 `.env` 로드 (`UPSTAGE_API_KEY` 확인)
   - `ChatUpstage(model="solar-pro4")` + `SystemMessage` / `HumanMessage`를 사용해 `convert_tone(text, target_audience)` 구현

4. **`backend/routers/convert.py`**
   - `POST /api/convert` 엔드포인트 구현 (`prefix="/api"` 기준 `/convert`)
   - 성공 시 `200 OK` (`ConvertResponse`), 유효성 오류 시 `422`, LLM 호출 실패 시 `500` (`"LLM API 호출 중 오류가 발생했습니다."`) 반환

5. **`backend/main.py`**
   - FastAPI 앱 생성 및 `CORSMiddleware` 설정 (`allow_origins=["*"]` 등)
   - `GET /health` → `{"status": "ok"}`
   - `app.include_router(convert.router, prefix="/api")`
   - 정적 페이지 라우팅 (`GET /` → `frontend/index.html`, `/css`, `/js` 정적 서빙; `frontend/` 파일 생성 전에도 앱 기동에 문제없도록 처리)

---

## 3. 검증 및 문서 최신화 계획

1. `backend/`에서 `uvicorn main:app --port 8000` 기동 확인
2. 엔드포인트 검증:
   - `GET /health` → `200 OK` (`{"status": "ok"}`)
   - `GET /docs` → `200 OK` (Swagger UI 확인)
   - `POST /api/convert` → 잘못된 요청(`422`) 및 실제 `solar-pro4` 변환 요청(`200 OK`) 확인
3. `PRD_업무말투변환기.md` 업데이트:
   - `2. 완료 체크리스트` 백엔드 항목 체크 (`[x]`, 정적 페이지 라우팅은 `STEP 3`에서 `index.html` 생성 후 최종 확인)
   - `8. 단계별 구현 순서` `STEP 2. 백엔드 구현` 완료 체크(`[x]`)
4. 본 계획서 상태 `완료`로 갱신
