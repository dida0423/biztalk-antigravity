# Swagger UI API 자동 테스트 결과 보고서

- **테스트 일시**: 2026-12-28
- **테스트 대상**: `http://localhost:8000/docs` (업무 말투 변환기 API `0.1.0`)
- **테스트 도구**: Playwright MCP (Chromium, Headless)
- **전체 결과**: **PASS (2 / 2 성공)**

---

## 1. 테스트 요약

| 번호 | 엔드포인트 | 메서드 | 예상 결과 | 실제 상태 코드 | 결과 |
|------|------------|--------|-----------|----------------|------|
| 1 | `/health` | `GET` | `{"status": "ok"}` 반환 | `200 OK` | ✅ PASS |
| 2 | `/api/convert` | `POST` | `solar-pro4` 기반 말투 변환 JSON 반환 | `200 OK` | ✅ PASS |

---

## 2. 상세 테스트 결과

### 2-1. `GET /health`

- **요청 URL**: `http://localhost:8000/health`
- **응답 상태 코드**: `200`
- **응답 본문**:
  ```json
  {
    "status": "ok"
  }
  ```
- **화면 캡처**:

  ![GET /health 테스트 결과](./health_check_result-2026-12-28T06-47-19-411Z.png)

---

### 2-2. `POST /api/convert`

- **요청 URL**: `http://localhost:8000/api/convert`
- **요청 본문**:
  ```json
  {
    "text": "내일까지 보고서 제출 어려울 것 같음",
    "target_audience": "boss"
  }
  ```
- **응답 상태 코드**: `200`
- **응답 본문**:
  ```json
  {
    "converted_text": "죄송합니다만, 부득이하게 내일 보고서 제출이 어려울 것 같습니다. 현재 일정이 예상보다 다소 지연되고 있어 기한 내 완료에 차질이 생길 것 같습니다. 정확한 완료 시점은 정리하여 다시 말씀드리겠습니다.",
    "target_audience": "boss",
    "original_text": "내일까지 보고서 제출 어려울 것 같음"
  }
  ```
- **화면 캡처**:

  ![POST /api/convert 테스트 결과](./convert_api_result-2026-12-28T06-47-48-031Z.png)
