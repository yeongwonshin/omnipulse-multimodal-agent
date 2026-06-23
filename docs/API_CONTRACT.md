# API Contract

## POST /v1/intake/text

텍스트 기반 케이스를 생성하고 즉시 분석 결과를 반환합니다.

```json
{
  "tenant_id": "demo-public-agency",
  "source": "citizen-portal",
  "title": "도로 파손 민원",
  "text": "도로가 파손되어 위험합니다."
}
```

## POST /v1/intake/files

텍스트와 하나 이상의 파일을 함께 업로드합니다.

Multipart fields:

- `tenant_id`
- `source`
- `title`
- `text`
- `files[]`

## GET /v1/cases

케이스 목록을 반환합니다.

Query parameters:

- `tenant_id`
- `risk_level`
- `status`

## GET /v1/cases/{case_id}

개별 케이스 상세와 Evidence Graph를 반환합니다.

## POST /v1/agents/{case_id}/run

케이스에 대해 Agent Orchestrator를 재실행합니다.

## POST /v1/workflows/{case_id}/approve

Human Review 후 추천 워크플로를 승인합니다.

