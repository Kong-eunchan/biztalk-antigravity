# AGENTS.md — 업무 말투 변환기 (BizTalk)

이 문서는 **업무 말투 변환기(`biztalk_antigravity`)** 프로젝트의 개요와, Antigravity 에이전트가 본 프로젝트를 개발·유지보수할 때 반드시 준수해야 할 규칙을 정의합니다.

---

## 1. 프로젝트 개요

- **서비스명**: 업무 말투 변환기 (BizTalk)
- **목적**: 사용자가 편하게 입력한 문장을 수신 대상에 맞는 적절한 비즈니스 말투로 자동 변환해주는 웹 서비스 (One Day 프로젝트)
- **대상 사용자**: 신입 사원, 실무 담당자, 비즈니스 커뮤니케이션 표현 작성에 어려움을 겪는 사용자
- **핵심 문서**:
  - [개요서_업무말투변환기.md](./개요서_업무말투변환기.md) — 서비스 목적, 대상 사용자, 핵심 기능 및 실습 흐름
  - [PRD_업무말투변환기.md](./PRD_업무말투변환기.md) — 바이브 코딩 3원칙, 완료 체크리스트, 기술 스택, API 명세, 단계별 구현 순서

### 기능 범위
- **포함 (In-Scope)**:
  - **F-01 텍스트 입력**: 변환할 원문 입력
  - **F-02 수신 대상 선택**: 4종 (`boss`: 상사/임원, `colleague`: 타팀 동료, `client`: 고객/외부, `team`: 팀 내 동료)
  - **F-03 말투 변환 처리**: FastAPI → LangChain(`langchain-upstage`) → Upstage `solar-pro4` 호출
  - **F-04 결과 출력** / **F-05 로딩 표시** / **F-06 결과 복사(클립보드)**
- **제외 (Out-of-Scope)**:
  - 로그인 / 회원 기능
  - 변환 이력 DB 저장
  - 과도한 디자인 고도화 및 복잡한 에러 재시도 로직

---

## 2. 기술 스택 및 도구

| 영역 | 기술 / 도구 | 비고 |
|------|-------------|------|
| 프론트엔드 | HTML5 / CSS3 / JavaScript (ES6+) | 프레임워크 없음 (Vanilla) |
| 백엔드 | Python 3.11+ / FastAPI / Uvicorn / Pydantic | Swagger UI(`/docs`) 및 정적 페이지(`index.html`) 라우팅 |
| AI 연동 | `langchain`, `langchain-upstage` | Upstage `solar-pro4` 모델 사용 |
| 환경 변수 | `python-dotenv` | `.env` 내 `UPSTAGE_API_KEY` 관리 |
| 버전 관리 / 배포 | Git / GitHub / Vercel | 프론트엔드·백엔드 배포 |
| MCP 서버 | `context7`, `playwright`, `github` | `.agents/mcp_config.json` 설정 |
| 에이전트 스킬 | `karpathy-guidelines`, `frontend-design` | `.agents/skills/` 내 지침 적용 |

---

## 3. 현재 프로젝트 구조 및 목표 구현 구조

### 현재 구조 (STEP 2 백엔드 구현 완료)
```text
biztalk_antigravity/
├── .agents/
│   ├── mcp_config.json                  # github, context7, playwright MCP 설정
│   └── skills/
│       ├── frontend-design/SKILL.md     # UI/UX 디자인 및 카피라이팅 지침
│       └── karpathy-guidelines/SKILL.md # LLM 코딩 실수 방지 행동 지침
├── .venv/                               # Python 3.12.10 가상환경 (Git 제외)
├── plans/
│   └── step1_environment_setup.md       # STEP 1 실행 계획
├── backend/
│   ├── models/                          # Pydantic 스키마 (STEP 2 구현 예정)
│   ├── prompts/                         # 프롬프트 템플릿 (STEP 2 구현 예정)
│   ├── routers/                         # API 라우터 (STEP 2 구현 예정)
│   ├── services/                        # LLM 연동 서비스 (STEP 2 구현 예정)
│   └── requirements.txt                 # 검증된 최신 패키지 버전 명시
├── frontend/
│   ├── css/                             # 스타일시트 (STEP 3 구현 예정)
│   └── js/                              # 프론트엔드 스크립트 (STEP 3 구현 예정)
├── .env                                 # API 키 등 환경 변수 (Git 제외, 열람/출력 금지)
├── .gitignore                           # .env, .venv/, __pycache__/ 등 제외 설정
├── AGENTS.md                            # 프로젝트 개요 및 Antigravity 규칙
├── PRD_업무말투변환기.md                 # 제품 요구사항 명세서
└── 개요서_업무말투변환기.md               # 프로그램 개요서
```

### 목표 구현 구조 (PRD 기준)
```text
biztalk_antigravity/
├── .venv/                               # Python 가상환경
├── plans/                               # 단계별 실행 계획 (Markdown)
├── backend/
│   ├── main.py                          # FastAPI 앱 + CORS + 정적 페이지 라우팅
│   ├── routers/convert.py               # POST /api/convert 라우터
│   ├── services/tone_converter.py       # LangChain + solar-pro4 연동
│   ├── prompts/templates.py             # 수신 대상별 프롬프트 템플릿 (4종)
│   ├── models/schemas.py                # Pydantic 요청/응답 스키마
│   └── requirements.txt                 # 검증된 최신 패키지 버전 명시
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
├── .env
├── .gitignore
├── AGENTS.md
├── PRD_업무말투변환기.md
└── 개요서_업무말투변환기.md
```

---

## 4. Antigravity 개발 규칙

### 4-1. PRD 바이브 코딩 3원칙
1. **완료 기준 우선**: PRD의 완료 체크리스트와 요청된 범위만 구현합니다. 요청되지 않은 기능(로그인, DB 등)을 임의로 추가하지 않습니다.
2. **조사 먼저, 구현 나중**: 외부 라이브러리(`fastapi`, `langchain`, `langchain-upstage`, `pydantic`)나 API 연동 전 공식 문서 및 `context7` MCP를 통해 최신 버전과 사용법(`ChatUpstage`, `solar-pro4`)을 먼저 확인한 뒤 코드를 작성합니다.
3. **버그는 분석 먼저, 수정 나중**: 오류 발생 시 임의로 코드를 고치지 않고, 원인을 먼저 설명한 뒤 사용자 확인을 거쳐 수정합니다.

### 4-2. `karpathy-guidelines` 코딩 행동 지침
[SKILL.md](./.agents/skills/karpathy-guidelines/SKILL.md)에 따라 다음 4가지 원칙을 준수합니다.
- **Think Before Coding**: 가정을 명시적으로 드러내고, 요구사항이 모호하거나 여러 해석이 가능하면 임의로 선택하지 않고 질문합니다. 더 단순한 대안이 있으면 먼저 제안합니다.
- **Simplicity First**: 문제를 해결하는 최소한의 단순한 코드만 작성합니다. 요청되지 않은 기능, 일회성 코드에 대한 과도한 추상화, 불필요한 설정/예외 처리를 넣지 않습니다.
- **Surgical Changes**: 요청과 직접 관련된 부분만 수정합니다. 무관한 인접 코드·주석·포맷팅을 임의로 변경하거나 기존 dead code를 섣불리 삭제하지 않습니다(내 변경으로 생긴 미사용 항목만 정리).
- **Goal-Driven Execution**: "작동하게 만들기" 대신 검증 가능한 성공 기준을 먼저 정의하고 확인될 때까지 검증합니다.

### 4-3. `frontend-design` UI 지침
[SKILL.md](./.agents/skills/frontend-design/SKILL.md)에 따라 다음 원칙을 준수합니다.
- 흔한 AI 템플릿 패턴(무분별한 카드 나열, 불필요한 ALL-CAPS 라벨, 일괄 fade-slide-up 모션 등)을 피하고, 목적("빠르고 명확한 업무 말투 변환")에 맞는 의도적인 레이아웃과 타이포그래피를 설계합니다.
- **2단계 구현**: 색상(4~6개 hex)·타이포그래피·레이아웃(와이어프레임 포함) 계획을 먼저 작성하고 검토한 뒤 HTML/CSS/JS 코드를 작성합니다.
- UI 문구는 사용자 관점의 명확한 능동태를 사용합니다(예: `제출` → `변환하기`, `복사하기`).
- 반응형 레이아웃, 키보드 포커스, 명확한 로딩/오류 상태 안내를 기본으로 포함합니다.

### 4-4. 보안, 환경 및 실행 안전 규칙
- **`.env` 절대 보호**: `.env` 파일의 내용을 읽거나, 터미널/응답에 출력하거나, 임의로 수정하지 않습니다. `.gitignore`에 `.env`가 유지되는지 항상 확인하고, 필요 시 `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/`를 추가합니다.
- **가상환경 및 의존성**: 백엔드 의존성은 `.venv` 가상환경과 `backend/requirements.txt`를 기준으로 관리합니다.
- **사전 확인 필수**: 패키지 설치(`pip install` 등), 파괴적 작업(파일 삭제, Git 강제 명령), 사용자 확인 없는 `git commit` 및 `git push`는 반드시 사전 설명 및 사용자 승인을 받은 후 실행합니다.

### 4-5. MCP 활용 규칙
- **`context7` MCP**: `fastapi`, `langchain`, `langchain-upstage`, `pydantic` 등의 최신 API 시그니처와 버전을 코드 작성 전에 선조회할 때 사용합니다.
- **`playwright` MCP**: 프론트엔드 구현 후 브라우저 렌더링, 버튼 동작, API 연동 E2E 검증 시 사용합니다.
- **`github` MCP**: 원격 저장소 연동 및 배포 준비 시 사용자 확인 후 사용합니다.

---

## 5. API 및 검증 체크리스트

### API 명세 요약
- `POST /api/convert`
  - **요청**: `{ "text": string (1자 이상), "target_audience": "boss" | "colleague" | "client" | "team" }`
  - **응답 (200)**: `{ "converted_text": string, "target_audience": string, "original_text": string }`
  - **오류**: `422` (유효성 검증 실패), `500` (LLM API 호출 오류)
- `GET /health` → `{ "status": "ok" }`
- `GET /docs` → FastAPI Swagger UI

### 5-1. 백엔드 검증
- [x] FastAPI 서버 로컬 정상 실행 확인 (`uvicorn main:app --reload --port 8000`)
- [x] `GET /health` 호출 시 `200 OK` (`{"status": "ok"}`) 응답 확인
- [x] `GET /docs` Swagger UI 접속 및 API 명세 표시 확인
- [ ] 정적 페이지(`index.html`) 라우팅 동작 확인
- [x] `POST /api/convert` 호출 시 4종 수신 대상(`boss`, `colleague`, `client`, `team`)별 프롬프트 적용 및 Upstage `solar-pro4` 정상 응답 확인
- [x] 필수값 누락 등 잘못된 입력에 대해 `422` 유효성 검증 오류 반환 확인
- [x] CORS 설정으로 프론트엔드에서의 API 호출 허용 확인
- [x] `.env` 내 `UPSTAGE_API_KEY` 로드 및 `.gitignore` 등록 유지 확인

### 5-2. 프론트엔드 검증
- [ ] 원문 텍스트 입력창 및 4종 수신 대상 선택 버튼(단일 선택 활성화) 동작 확인
- [ ] `[변환하기]` 버튼 클릭 시 `POST /api/convert` 호출 확인
- [ ] API 처리 중 로딩 상태 표시 및 오류 발생 시 안내 메시지 출력 확인
- [ ] 변환 결과가 결과 영역에 정상 출력되는지 확인
- [ ] `[복사하기]` 버튼 클릭 시 클립보드 복사 동작 확인
- [ ] 반응형 레이아웃 및 키보드 포커스 동작 확인

---

## 6. PRD 및 AGENTS.md 문서 최신화

- 기능, API 명세, 디렉토리 구조, 기술 스택 또는 개발 규칙이 변경되면 코드 수정과 함께 [PRD_업무말투변환기.md](./PRD_업무말투변환기.md)와 [AGENTS.md](./AGENTS.md)를 즉시 최신 상태로 업데이트합니다.
- 각 단계 또는 기능 구현과 검증이 완료될 때마다 [PRD_업무말투변환기.md](./PRD_업무말투변환기.md)의 **2. 완료 체크리스트**와 **8. 단계별 구현 순서** 항목을 완료(`[x]`)로 갱신합니다.

---

## 7. Plan 수립 및 저장

- 단계별 구현 요청 시(또는 다중 파일에 영향을 주는 작업 시) 실제 구현에 들어가기 전 `plans/` 폴더에 Markdown 형식으로 실행 계획을 작성·저장합니다. (예: `plans/step1-env-setup.md`, `plans/step2-backend.md`)
- 각 실행 계획에는 다음 내용을 반드시 포함합니다:
  1. **세부 실행 절차**: 생성/수정 대상 파일, 작업 순서, 구현 범위
  2. **필요한 기술**: 사용 라이브러리, API, 참조할 MCP/스킬
  3. **완료 조건 및 검증 기준**: 실행 명령, API 응답 확인, UI 동작 확인 등 측정 가능한 기준
- 작성한 계획은 사용자에게 먼저 제시하고 **확인 및 승인을 받은 후에만** 실제 구현(코드 작성, 패키지 설치 등)을 시작합니다.
