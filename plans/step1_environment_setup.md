# STEP 1. 환경 준비 실행 계획

> **참조 문서**: [AGENTS.md](../AGENTS.md), [PRD_업무말투변환기.md](../PRD_업무말투변환기.md)  
> **상태**: 계획 수립 완료 (사용자 승인 대기 중 — 실제 파일 생성 및 패키지 설치 미진행)

---

## 1. 현재 상태 점검

실제 작업 전 확인한 현재 프로젝트 상태는 다음과 같습니다.

- **Python 환경**: 로컬에 `Python 3.12.10` 설치됨 (PRD 요구사항 `Python 3.11+` 충족)
- **Git / GitHub**: `main` 브랜치가 `origin/main`과 연결되어 있음
- **`.env` 파일**: 프로젝트 루트에 이미 존재함 (보안 규칙상 파일 내용은 열람·출력하지 않음)
- **`.gitignore` 파일**: 현재 `.env`만 등록되어 있어 Python 가상환경(`.venv/`) 및 캐시(`__pycache__/`, `*.pyc`) 등 추가 필요
- **미생성 항목**: `.venv/`, `backend/`, `frontend/` 디렉토리 및 `backend/requirements.txt`

---

## 2. 세부 실행 절차

### 2-1. 생성 및 수정 대상 파일
| 구분 | 경로 | 작업 내용 |
|------|------|-----------|
| 수정 | `.gitignore` | `.venv/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/` 추가 (`.env` 유지) |
| 생성 | `backend/requirements.txt` | 검증된 최신 라이브러리 목록 및 버전 명시 |
| 생성 | `backend/` 하위 구조 | `routers/`, `services/`, `prompts/`, `models/` 디렉토리 및 `__init__.py` (또는 빈 구조) 준비 |
| 생성 | `frontend/` 하위 구조 | `css/`, `js/` 디렉토리 준비 |
| 생성 | `.venv/` | Python 3.12 가상환경 생성 및 패키지 설치 (Git 추적 제외) |

### 2-2. 작업 순서
1. **디렉토리 구조 생성**
   - PRD 6장 기준에 따라 `backend/`(`routers/`, `services/`, `prompts/`, `models/`)와 `frontend/`(`css/`, `js/`) 디렉토리를 생성합니다.
2. **`.gitignore` 보완**
   - 기존 `.env` 항목을 유지하면서 `.venv/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/`를 추가합니다.
3. **`backend/requirements.txt` 작성**
   - Context7 및 공식 문서로 확인한 패키지 구성을 바탕으로 `backend/requirements.txt`를 작성합니다.
   - 설치 시점의 PyPI 최신 안정 버전을 확인(`pip index versions` 또는 설치 후 `pip freeze`)하여 버전을 명시합니다.
4. **가상환경(`.venv`) 생성 및 의존성 설치** *(사용자 사전 승인 필수)*
   - Windows PowerShell 기준 가상환경 생성:
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - 패키지 설치:
     ```powershell
     pip install -r backend/requirements.txt
     ```
5. **`.env` 및 `UPSTAGE_API_KEY` 연동 준비 확인**
   - `.env` 파일의 내용을 직접 출력하지 않고, Python 스크립트를 통해 `load_dotenv()` 실행 후 환경 변수 로드 여부(`bool(os.getenv("UPSTAGE_API_KEY"))`)만 간접 확인합니다.

---

## 3. 필요한 기술 및 라이브러리 (Context7·공식 문서 확인 결과)

| 라이브러리 | 용도 | Context7·공식 문서 확인 사항 |
|------------|------|-------------------------------|
| `fastapi[standard]` | 웹 API 프레임워크 | FastAPI `0.112.0` 이후부터 `pip install "fastapi[standard]"`로 설치해야 `uvicorn[standard]`, `fastapi-cli`, `httpx` 등 표준 의존성이 함께 포함됨 |
| `uvicorn` | ASGI 서버 | `uvicorn main:app --reload --port 8000`으로 로컬 서버 실행 (`fastapi[standard]`에 포함되나 명시적 관리 가능) |
| `langchain` | LLM 오케스트레이션 | Python 3.11+ 필요 (`pip install -U langchain`). 최신 버전에서 `from langchain.messages import SystemMessage, HumanMessage` 사용 지원 |
| `langchain-upstage` | Upstage LLM 연동 | `pip install -U langchain-upstage`. `ChatUpstage` 클래스 제공 (`BaseChatOpenAI` 상속), `UPSTAGE_API_KEY` 환경 변수를 자동 인식하여 `chat.invoke([SystemMessage(...), HumanMessage(...)])` 호출 |
| `python-dotenv` | `.env` 로드 | `from dotenv import load_dotenv; load_dotenv()` 호출 시 상위 디렉토리까지 탐색해 `os.environ`에 반영 (기본값 `override=False`) |
| `pydantic` | 요청/응답 스키마 검증 | Pydantic v2 `BaseModel`, `Field(min_length=1)`, `typing.Literal["boss", "colleague", "client", "team"]` 기반 유효성 검증 |

### AI 모델 확인 (`Upstage Console` 공식 문서)
- **모델명**: `solar-pro4` (버전 `solar-pro4-260806`의 별칭)
- **특징**: 한국어·영어·일본어 완벽 지원, 최대 512K 컨텍스트 및 128K 출력 토큰, 채팅·추론·구조화 출력 지원

### 참조할 MCP 및 스킬
- **`context7` MCP**: `backend/requirements.txt` 작성 및 STEP 2 구현 시 최신 API 시그니처 재확인
- **`karpathy-guidelines` 스킬**: 불필요한 패키지·설정·추상화 없이 STEP 1 범위에만 집중

---

## 4. 완료 조건 및 검증 기준

아래 기준을 모두 충족하면 STEP 1이 완료됩니다.

1. **디렉토리 및 `.gitignore` 검증**
   - `backend/`(4개 하위 폴더 포함)와 `frontend/`(2개 하위 폴더 포함)가 존재함
   - `git status` 실행 시 `.env`와 `.venv/`가 추적 대상(`Untracked` / `Changes`)에 나타나지 않음
2. **가상환경 및 패키지 설치 검증**
   - `.venv\Scripts\python.exe --version` 실행 시 `Python 3.12.10` 출력
   - `.venv\Scripts\python.exe -c "import fastapi, uvicorn, langchain, langchain_upstage, dotenv, pydantic; print('OK')"` 실행 시 오류 없이 `OK` 출력
   - `backend/requirements.txt`에 사용 패키지와 버전이 기록됨
3. **환경 변수 로드 검증** (`.env` 내용 노출 없이 확인)
   - `.venv\Scripts\python.exe -c "from dotenv import load_dotenv; import os; load_dotenv(); print(bool(os.getenv('UPSTAGE_API_KEY')))"` 실행 시 `True` 출력

---

## 5. 다음 단계 안내

본 계획 검토 후 승인해 주시면, 패키지 설치(`.venv` 생성 및 `pip install`)에 대한 사전 확인을 거쳐 **STEP 1 환경 준비**를 실행하겠습니다.
