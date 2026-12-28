# Swagger UI API 자동 테스트 결과 보고서

- **테스트 일시**: 2026-12-28 15:46 ~ 15:47 (KST)
- **테스트 대상**: `http://localhost:8000/docs` (업무 말투 변환기 BizTalk FastAPI Swagger UI)
- **테스트 도구**: Playwright MCP (`chromium`, `1280x900`, headless)
- **종합 결과**: **PASS (2 / 2 성공)**

---

## 1. 테스트 요약

| 번호 | 엔드포인트 | 메서드 | 요청 내용 | 응답 코드 | 판정 |
|------|------------|--------|-----------|-----------|------|
| 1 | `/health` | `GET` | 파라미터 없음 | `200 OK` | PASS |
| 2 | `/api/convert` | `POST` | `{"text": "내일까지 보고서 제출 어려울 것 같음", "target_audience": "boss"}` | `200 OK` | PASS |

---

## 2. Swagger UI 초기 화면

- `http://localhost:8000/docs` 접속 시 FastAPI OpenAPI 3.1 명세(`업무 말투 변환기 (BizTalk) 0.1.0`)와 `POST /api/convert`, `GET /health`, `GET /` 엔드포인트 및 스키마(`ConvertRequest`, `ConvertResponse`)가 정상 렌더링됨을 확인했습니다.

![Swagger UI 초기 화면](./01_swagger_home-2026-12-28T06-46-19-699Z.png)

---

## 3. `GET /health` 테스트 결과

- **Request URL**: `http://localhost:8000/health`
- **Status Code**: `200`
- **Response Headers**: `content-type: application/json`, `server: uvicorn`
- **Response Body**:
  ```json
  {
    "status": "ok"
  }
  ```

![GET /health 테스트 결과](./02_health_result-2026-12-28T06-46-51-359Z.png)

---

## 4. `POST /api/convert` 테스트 결과

- **Request URL**: `http://localhost:8000/api/convert`
- **Request Body**:
  ```json
  {
    "text": "내일까지 보고서 제출 어려울 것 같음",
    "target_audience": "boss"
  }
  ```
- **Status Code**: `200`
- **Response Headers**: `access-control-allow-origin: *`, `content-type: application/json`, `server: uvicorn`
- **Response Body**:
  ```json
  {
    "converted_text": "내일 보고서 제출이 어려울 것으로 예상됩니다.",
    "target_audience": "boss",
    "original_text": "내일까지 보고서 제출 어려울 것 같음"
  }
  ```

![POST /api/convert 테스트 결과](./03_convert_result-2026-12-28T06-47-29-884Z.png)
