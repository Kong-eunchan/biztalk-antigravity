# AGENTS.md — 업무 말투 변환기 (BizTalk)

이 문서는 **업무 말투 변환기(`biztalk_antigravity`)** 프로젝트의 개요와, Antigravity 에이전트가 본 프로젝트를 개발·유지보수할 때 반드시 준수해야 할 규칙을 정의합니다.

---

## 1. 프로젝트 개요

- **서비스명**: 업무 말투 변환기 (BizTalk)
- **목적**: 사용자가 편하게 입력한 문장을 수신 대상에 맞는 적절한 비즈니스 말투로 자동 변환해주는 웹 서비스 (One Day 프로젝트)
- **핵심 문서**:
  - [개요서_업무말투변환기.md](./개요서_업무말투변환기.md) — 서비스 목적, 대상 사용자, 핵심 기능 및 실습 범위
  - [PRD_업무말투변환기.md](./PRD_업무말투변환기.md) — 완료 체크리스트, 기술 스택, API 명세, 디렉토리 구조, 구현 순서

### 핵심 기능 (In-Scope)
- **F-01 텍스트 입력**: 변환할 원문 입력
- **F-02 수신 대상 선택**: 4종 (`boss`: 상사/임원, `colleague`: 타팀 동료, `client`: 고객/외부, `team`: 팀 내 동료)
- **F-03 말투 변환 처리**: FastAPI → LangChain(`langchain-upstage`) → Upstage `solar-pro4` 호출
- **F-04 결과 출력** / **F-05 로딩 표시** / **F-06 결과 복사(클립보드)**

### 제외 범위 (Out-of-Scope)
- 로그인 / 회원 기능
- 변환 이력 DB 저장
- 과도한 디자인 고도화 및 복잡한 에러 재시도 로직

---

## 2. 기술 스택

| 영역 | 기술 | 비고 |
|------|------|------|
| 프론트엔드 | HTML5 / CSS3 / JavaScript (ES6+) | 프레임워크 없음 (Vanilla) |
| 백엔드 | Python 3.11+ / FastAPI / Uvicorn / Pydantic | Swagger UI(`/docs`) 및 정적 페이지(`index.html`) 라우팅 |
| AI 연동 | `langchain`, `langchain-upstage` | Upstage `solar-pro4` 모델 사용 |
| 환경 변수 | `python-dotenv` | `.env` 내 `UPSTAGE_API_KEY` 관리 |
| 버전 관리 / 배포 | Git / GitHub / Vercel | 프론트엔드·백엔드 배포 |

---

## 3. 프로젝트 구조

### 현재 구조 (문서 및 에이전트 설정 단계)
```text
biztalk_antigravity/
├── .agents/
│   ├── mcp_config.json                 # github, context7, playwright MCP 설정
│   └── skills/
│       ├── frontend-design/SKILL.md    # UI/UX 디자인 및 카피라이팅 지침
│       └── karpathy-guidelines/SKILL.md # LLM 코딩 실수 방지 행동 지침
├── .env                                # 환경 변수 (Git 제외, 열람/출력 금지)
├── .gitignore                          # 현재 .env 등록됨 (추후 __pycache__/ 등 확장)
├── PRD_업무말투변환기.md                # 제품 요구사항 명세서
└── 개요서_업무말투변환기.md              # 프로그램 개요서
```

### 구현 목표 구조 (PRD 기준)
```text
biztalk_antigravity/
├── .venv/                              # Python 가상환경
├── backend/
│   ├── main.py                         # FastAPI 앱 + CORS + 정적 페이지 라우팅
│   ├── routers/convert.py              # POST /api/convert 라우터
│   ├── services/tone_converter.py      # LangChain + solar-pro4 연동
│   ├── prompts/templates.py            # 수신 대상별 프롬프트 템플릿 (4종)
│   ├── models/schemas.py               # Pydantic 요청/응답 스키마
│   └── requirements.txt                # 최신 검증된 패키지 버전 명시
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

## 4. API 명세 요약

- `POST /api/convert`
  - **요청**: `{ "text": string (1자 이상), "target_audience": "boss" | "colleague" | "client" | "team" }`
  - **응답 (200)**: `{ "converted_text": string, "target_audience": string, "original_text": string }`
  - **오류**: `422` (유효성 검증 실패), `500` (LLM API 호출 오류)
- `GET /health` → `{ "status": "ok" }`
- `GET /docs` → FastAPI Swagger UI

---

## 5. Antigravity 필수 준수 규칙

### 5-1. 바이브 코딩 3원칙 (`PRD_업무말투변환기.md` 준수)
1. **완료 기준 우선**: PRD의 완료 체크리스트와 요청된 범위만 구현합니다. 요청되지 않은 기능(로그인, DB 등)을 임의로 추가하지 않습니다.
2. **조사 먼저, 구현 나중**: `fastapi`, `langchain`, `langchain-upstage` 등 외부 라이브러리 연동 전 `context7` MCP나 공식 문서를 통해 최신 버전과 사용법(`ChatUpstage`, `solar-pro4`)을 먼저 확인한 뒤 코드를 작성합니다.
3. **버그는 분석 먼저, 수정 나중**: 오류 발생 시 임의로 코드를 고치지 않고, 원인을 먼저 설명한 뒤 사용자 확인을 거쳐 수정합니다.

### 5-2. 코딩 행동 지침 (`.agents/skills/karpathy-guidelines/SKILL.md` 준수)
- **Think Before Coding**: 가정을 명시적으로 드러내고, 요구사항이 모호하거나 여러 해석이 가능하면 임의로 결정하지 말고 질문합니다.
- **Simplicity First**: 문제를 해결하는 최소한의 단순한 코드를 작성합니다. 일회성 코드에 과도한 추상화나 불필요한 설정 옵션을 만들지 않습니다.
- **Surgical Changes**: 요청과 직접 관련된 부분만 수정합니다. 무관한 기존 코드·주석·포맷팅을 임의로 변경하거나 기존 코드를 섣불리 삭제하지 않습니다.
- **Goal-Driven Execution**: "작동하게 만들기" 대신 검증 가능한 기준(예: `/health` 200 응답, `POST /api/convert` 4종 대상 호출 확인)을 세우고 확인합니다.

### 5-3. 프론트엔드 UI 지침 (`.agents/skills/frontend-design/SKILL.md` 준수)
- 흔한 AI 템플릿 패턴(무분별한 카드 나열, 불필요한 ALL-CAPS 라벨, 일괄 fade-slide-up 모션 등)을 피하고, 목적("빠르고 명확한 업무 말투 변환")에 맞는 의도적인 레이아웃과 타이포그래피를 설계합니다.
- **2단계 구현**: 색상·타이포·레이아웃 계획을 먼저 정리·검토한 뒤 HTML/CSS/JS 코드를 작성합니다.
- UI 문구는 사용자 관점의 명확한 능동태를 사용합니다(예: `제출` → `변환하기`, `복사하기`).
- 반응형 레이아웃, 키보드 포커스, 명확한 로딩/오류 상태 안내를 기본으로 포함합니다.

### 5-4. 보안 및 환경 관리
- **`.env` 절대 보호**: `.env` 파일의 내용을 읽거나, 터미널/응답에 출력하거나, 임의로 수정하지 않습니다. `.gitignore`에 `.env`가 유지되는지 항상 확인합니다.
- **패키지 및 명령 실행**: 패키지 설치(`pip install` 등)나 파괴적 작업(파일 삭제, Git 강제 명령, 자동 커밋/푸시)은 반드시 사용자에게 사전 설명 및 확인을 받은 후 실행합니다.
- **가상환경 사용**: 백엔드 의존성은 `.venv` 가상환경과 `backend/requirements.txt`를 기준으로 관리합니다.

---

## 6. MCP 서버 및 스킬 활용 가이드

- **`context7` MCP**: `langchain-upstage`, `fastapi`, `pydantic` 등의 최신 API 시그니처 및 버전 확인 시 사용
- **`playwright` MCP**: 프론트엔드 구현 후 브라우저 화면, 버튼 동작, API 연동 E2E 검증 시 사용
- **`github` MCP**: 원격 저장소 연동 및 배포 준비 시 사용 (사용자 확인 후 실행)
- **Skills**: 코드 작업 시 `karpathy-guidelines`, UI 작업 시 `frontend-design` 스킬 지침을 우선 적용
