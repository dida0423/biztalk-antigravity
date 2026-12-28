# AGENTS.md — 업무 말투 변환기 (BizTalk)

이 문서는 `biztalk_antigravity` 프로젝트에서 **Antigravity**가 코드를 계획·작성·수정·검증할 때 반드시 따라야 하는 프로젝트 개요와 작업 규칙을 정의합니다.

---

## 1. 프로젝트 개요

- **서비스명**: 업무 말투 변환기 (One Day 바이브 코딩 프로젝트)
- **목적**: 사용자가 편하게 입력한 문장을 수신 대상에 맞는 적절한 비즈니스 말투로 자동 변환
- **수신 대상 (4종)**:
  - `boss`: 상사 / 임원 (격식 있고 공손한 경어체)
  - `colleague`: 타팀 동료 (정중하고 협조적인 업무 어조)
  - `client`: 고객 / 외부 (친절하고 신뢰감을 주는 서비스 어조)
  - `team`: 팀 내 동료 (간결하고 실무적인 어조)
- **핵심 참고 문서**:
  - [개요서_업무말투변환기.md](./개요서_업무말투변환기.md)
  - [PRD_업무말투변환기.md](./PRD_업무말투변환기.md)

### 기술 스택
| 영역 | 기술 | 비고 |
|------|------|------|
| 프론트엔드 | HTML5 / CSS3 / JavaScript (ES6+) | 프레임워크 미사용 |
| 백엔드 | Python 3.11+ / FastAPI / Uvicorn | Swagger UI(`/docs`) 제공 |
| AI 연동 | `langchain`, `langchain-upstage` | 최신 버전 사용 |
| AI 모델 | Upstage `solar-pro4` | |
| 환경 변수 | `python-dotenv` | `.env` 내 `UPSTAGE_API_KEY` |
| 배포 | GitHub + Vercel | 프론트엔드/백엔드 연동 |

---

## 2. 프로젝트 구조

현재 루트에는 기획 문서와 에이전트 설정(`.agents/skills/`)이 있으며, PRD 기준 구현 목표 구조는 다음과 같습니다.

```text
biztalk_antigravity/
├── .agents/
│   ├── mcp_config.json
│   └── skills/
│       ├── frontend-design/SKILL.md
│       └── karpathy-guidelines/SKILL.md
├── .venv/                         # Python 가상환경 (생성 예정)
├── backend/                       # FastAPI 백엔드 (구현 예정)
│   ├── main.py                    # FastAPI 앱 + CORS + 정적 페이지 라우팅
│   ├── routers/convert.py         # POST /api/convert 라우터
│   ├── services/tone_converter.py # LangChain + solar-pro4 연동
│   ├── prompts/templates.py       # 수신 대상별 프롬프트 템플릿
│   ├── models/schemas.py          # Pydantic 요청/응답 스키마
│   └── requirements.txt
├── frontend/                      # 정적 웹 UI (구현 예정)
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
├── .env                           # API 키 (Git 제외, 조회/출력/수정 금지)
├── .gitignore
├── 개요서_업무말투변환기.md
├── PRD_업무말투변환기.md
└── AGENTS.md
```

---

## 3. Antigravity 필수 준수 규칙

### A. 개발 및 문제 해결 원칙 (PRD + Karpathy Guidelines)
1. **범위 엄수 (완료 기준 우선)**
   - `PRD_업무말투변환기.md`의 완료 체크리스트에 명시된 기능만 구현합니다.
   - 요청하지 않은 기능(로그인/회원가입, 변환 이력 DB 저장, 과도한 에러 재시도 로직 등)을 임의로 추가하지 않습니다.
2. **조사 먼저, 구현 나중**
   - `langchain-upstage`, `solar-pro4`, `fastapi` 등 외부 API·라이브러리 연동 코드를 작성하기 전에 최신 패키지 버전 및 사용법(`context7` 또는 공식 문서)을 먼저 확인합니다.
3. **버그 분석 먼저, 수정 나중**
   - 에러가 발생하면 즉시 코드를 덮어쓰지 말고, 원인을 먼저 분석·설명한 뒤 수정을 진행합니다.
4. **단순성과 최소 변경 (`.agents/skills/karpathy-guidelines/SKILL.md`)**
   - 불필요한 추상화나 과잉 설계를 피하고, 문제를 해결하는 가장 단순하고 명확한 코드를 작성합니다.
   - 기존 코드 수정 시 요청된 부분만 외과수술처럼(Surgical) 변경합니다.
   - 가정이나 모호한 점이 있으면 추측하지 말고 사용자에게 먼저 확인합니다.

### B. 보안 및 환경 관리
1. **`.env` 파일 보호**: `.env` 파일의 내용을 읽거나, 출력하거나, 수정하거나, Git에 포함하지 않습니다.
2. **시크릿 하드코딩 금지**: `UPSTAGE_API_KEY` 등 민감 정보는 반드시 `python-dotenv`를 통해 환경 변수로 로드합니다.
3. **`.gitignore` 유지**: `.env`, `.venv/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/` 등이 누락되지 않도록 관리합니다.
4. **Git/파괴적 명령 금지**: 사용자 확인 없이 `git commit`, `git push`, `git reset --hard`, 대규모 파일 삭제 등을 자동 실행하지 않습니다.

### C. 백엔드 구현 규칙
1. **가상환경 및 의존성**: `.venv` 가상환경을 사용하고 `backend/requirements.txt`에 최신 의존성을 명시합니다.
2. **필수 엔드포인트**:
   - `GET /health` → `{"status": "ok"}`
   - `POST /api/convert` → 요청(`text`, `target_audience`), 응답(`converted_text`, `target_audience`, `original_text`)
   - 정적 페이지(`index.html`) 라우팅 및 Swagger UI(`/docs`) 동작 보장
3. **유효성 및 CORS**: `target_audience`는 `boss`, `colleague`, `client`, `team` 4종만 허용하며, 프론트엔드 연동을 위한 CORS 미들웨어를 설정합니다.

### D. 프론트엔드 & 디자인 규칙 (`.agents/skills/frontend-design/SKILL.md`)
1. **기술 제약**: 별도 프론트엔드 프레임워크 없이 순수 HTML5 / CSS3 / ES6+ JavaScript로 구현합니다.
2. **필수 UI/UX**: 원문 입력창, 수신 대상 4종 단일 선택 버튼, 변환하기 버튼(호출 중 로딩 표시), 결과 출력창, 클립보드 복사하기 버튼.
3. **디자인 프로세스**:
   - UI 작성·개편 시 뻔한 AI 템플릿 스타일을 피하고, 프로젝트 주제(한국어 비즈니스 커뮤니케이션 도구)에 맞는 의도적인 색상·타이포그래피·레이아웃을 먼저 설계(Plan → Review)한 뒤 구현(Build → Critique)합니다.
   - 반응형(모바일 포함), 키보드 포커스, 접근성 등 기본 품질을 유지합니다.

### E. 작업 진행 및 보고
1. **언어**: 모든 설명, 계획, 보고는 **한국어**로 작성합니다.
2. **계획 우선**: 5단계 이상이거나 다중 파일을 변경하는 작업은 실행 전 계획을 먼저 제시하고 사용자 승인을 받습니다.
3. **검증**: 코드 작성 후에는 로컬 서버 실행(`uvicorn main:app --reload --port 8000`), `/health` 및 `/api/convert` 응답, 프론트엔드 동작을 직접 확인한 결과만 사실대로 보고합니다.

### F. @PRD_업무말투변환기.md 문서와 AGENTS.md 문서 항상 최신화 하기
* 모든 변경사항이 발생하면 (예를 들어 기능이나 요구사항이 변경 되거나, 화면명세가 변경되거나, Source Code가 변경 되거나 라이브러리 버전이 변경되면) 관련된 markdown 문서들도 반드시 업데이트 합니다. 
* 구현이 완료된 사항들은 `@PRD_업무말투변환기.md\2. 완료 체크리스트`에 모두 체크표시를 해서 완료 되었음을 반드시 표시하세요.
* `@PRD_업무말투변환기.md\8. 단계별 구현 순서` 에서도 단계별로 구현이 완료되면 체크표시를 해서 완료 되었음을 반드시 표시하세요.

### G. 실행 및 테스트 (Running & Testing)

#### 4.1. 환경 설정
```bash
# uv를 사용한 가상환경 생성 및 의존성 설치
uv venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
```

#### 4.2. 백엔드 실행
```bash
cd backend
uvicorn main:app --reload --port 8000
```

#### 4.3. 프론트엔드 확인
- `frontend/index.html`은 `http://localhost:8000` 으로 확인합니다. 

### H. Plan 수립한 결과를 plans/ 폴더에 md 형식으로 저장하세요.
* 단계별 구현을 요청하면 먼저 단계별 plan markdown 문서를 @plans/ 폴더 아래에 작성하세요.
* plan을 먼저 작성하고 반드시 확인을 받으세요.