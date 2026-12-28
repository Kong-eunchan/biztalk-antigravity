# STEP 2. 백엔드 구현 실행 계획

> **참조 문서**: [AGENTS.md](../AGENTS.md), [PRD_업무말투변환기.md](../PRD_업무말투변환기.md)  
> **상태**: 계획 수립 완료 (사용자 승인 대기 중 — 실제 코드 작성 미진행)

---

## 1. 구현 목표 및 범위

PRD의 **STEP 2. 백엔드 구현** 및 **7. API 명세**에 따라 FastAPI 기반 백엔드 서버와 Upstage `solar-pro4` 말투 변환 API를 구현합니다.

### 포함 범위 (In-Scope)
- `POST /api/convert` 엔드포인트 구현 (4종 수신 대상별 프롬프트 적용)
- `GET /health` 헬스 체크 엔드포인트 구현
- `GET /docs` FastAPI 기본 Swagger UI 제공
- CORS 미들웨어 설정 (`allow_origins=["*"]`)
- 정적 페이지(`frontend/index.html`) 라우팅 설정 (STEP 3에서 `frontend/index.html` 생성 시 즉시 서빙 가능하도록 구성, 파일 미존재 시에도 서버 기동 오류 방지)

### 제외 범위 (Out-of-Scope)
- 로그인 / 회원 기능, DB 저장, 복잡한 에러 재시도 로직

---

## 2. 세부 실행 절차

### 2-1. 생성 대상 파일
| 순서 | 파일 경로 | 역할 및 구현 내용 |
|------|-----------|-------------------|
| 1 | `backend/models/schemas.py` | Pydantic v2 요청(`ConvertRequest`)·응답(`ConvertResponse`) 스키마 정의 |
| 2 | `backend/prompts/templates.py` | 4종 수신 대상(`boss`, `colleague`, `client`, `team`)별 시스템 프롬프트 딕셔너리 정의 |
| 3 | `backend/services/tone_converter.py` | `load_dotenv()` 로드 및 `ChatUpstage(model="solar-pro4")` 호출 로직 구현 |
| 4 | `backend/routers/convert.py` | `APIRouter` 기반 `POST /convert` 라우터 및 `500` 예외 처리 구현 |
| 5 | `backend/main.py` | FastAPI 앱 생성, `CORSMiddleware`, `/api` 라우터 등록, `GET /health`, 정적 페이지 라우팅 설정 |

> 필요 시 패키지 임포트 호환성을 위해 `backend/` 하위 폴더에 빈 `__init__.py`를 추가할 수 있습니다. (`karpathy-guidelines`에 따라 최소한의 단순한 코드만 작성)

### 2-2. 파일별 설계 요약
1. **`backend/models/schemas.py`**
   - `TargetAudience = Literal["boss", "colleague", "client", "team"]`
   - `ConvertRequest(BaseModel)`:
     - `text: str = Field(min_length=1)` (공백만 입력되는 경우 방지용 최소 검증 포함 여부 확인)
     - `target_audience: TargetAudience`
   - `ConvertResponse(BaseModel)`:
     - `converted_text: str`
     - `target_audience: TargetAudience`
     - `original_text: str`
2. **`backend/prompts/templates.py`**
   - `PROMPTS: dict[str, str]`에 PRD 5장 기준 4종(`boss`, `colleague`, `client`, `team`) 시스템 프롬프트 정의
   - 원문의 핵심 의미를 유지하면서 수신 대상에 맞는 말투로만 변환하고, 불필요한 부연 설명 없이 변환된 메시지만 반환하도록 프롬프트 구성
3. **`backend/services/tone_converter.py`**
   - `load_dotenv()`로 `.env`의 `UPSTAGE_API_KEY` 로드
   - `ChatUpstage(model="solar-pro4")` 인스턴스 생성 후 `[SystemMessage(content=system_prompt), HumanMessage(content=text)]`로 `invoke()` 호출
   - 응답 `response.content` 문자열 반환
4. **`backend/routers/convert.py`**
   - `router = APIRouter()`
   - `@router.post("/convert", response_model=ConvertResponse)`
   - `convert_tone(request.text, request.target_audience)` 호출 후 `ConvertResponse` 반환
   - LLM 호출 실패 시 `HTTPException(status_code=500, detail="LLM API 호출 중 오류가 발생했습니다.")` 반환
5. **`backend/main.py`**
   - `app = FastAPI(title="업무 말투 변환기 (BizTalk)")`
   - `CORSMiddleware` 등록 (`allow_origins=["*"]`, `allow_methods=["*"]`, `allow_headers=["*"]`)
   - `app.include_router(convert.router, prefix="/api")`
   - `@app.get("/health")` → `{"status": "ok"}`
   - 정적 파일 라우팅: `frontend/` 디렉토리가 존재할 때 `GET /`에서 `frontend/index.html`을 반환하고, 정적 자산(`css/`, `js/`)을 마운트 (STEP 3 이전에도 `/health`, `/docs`, `/api/convert`가 정상 동작하도록 `os.path.exists` 가드 적용)

---

## 3. 필요한 기술 및 라이브러리

- **프레임워크 / 서버**: `fastapi==0.169.1`, `uvicorn==0.58.0` (`uvicorn main:app --reload --port 8000`)
- **데이터 검증**: `pydantic==2.14.4` (`BaseModel`, `Field`, `Literal`)
- **AI / LLM**: `langchain==1.7.1` (`SystemMessage`, `HumanMessage`), `langchain-upstage==0.7.7` (`ChatUpstage`, `model="solar-pro4"`)
- **환경 변수**: `python-dotenv==1.2.5` (`load_dotenv()`)
- **참조 MCP / 스킬**:
  - `context7` MCP: `APIRouter`, `StaticFiles`, `ChatUpstage` 최신 시그니처 확인 완료
  - `karpathy-guidelines` 스킬: 요청 범위 내 최소 코드 작성, 불필요한 추상화 지양

---

## 4. 완료 조건 및 검증 기준

서버를 `backend/` 디렉토리에서 실행(`.venv\Scripts\uvicorn.exe main:app --port 8000`)한 상태에서 아래 항목을 모두 검증합니다.

1. **서버 기동 및 기본 엔드포인트**
   - `GET http://localhost:8000/health` → `200 OK` 및 `{"status": "ok"}` 확인
   - `GET http://localhost:8000/docs` → `200 OK` (Swagger UI HTML 정상 응답) 확인
2. **유효성 검증 (422 오류)**
   - `POST http://localhost:8000/api/convert`에 `{"text": "", "target_audience": "boss"}` 또는 잘못된 `target_audience` 전달 시 `422` 응답 확인
3. **LLM 변환 동작 (4종 수신 대상)**
   - `POST http://localhost:8000/api/convert`에 `boss`, `colleague`, `client`, `team` 각각으로 요청 시 `200 OK` 및 `converted_text`, `target_audience`, `original_text` 필드 정상 반환 확인
4. **CORS 설정 확인**
   - `Origin` 헤더를 포함한 요청 시 `Access-Control-Allow-Origin` 응답 헤더 확인
5. **문서 최신화**
   - 검증 완료 후 [PRD_업무말투변환기.md](../PRD_업무말투변환기.md) 및 [AGENTS.md](../AGENTS.md)의 백엔드 체크리스트와 `STEP 2` 항목을 완료(`[x]`)로 갱신

---

## 5. 다음 단계 안내

본 계획을 검토하시고 승인해 주시면, 순서대로 백엔드 파일 5개를 구현하고 로컬 서버 실행 및 API 검증을 진행하겠습니다.
