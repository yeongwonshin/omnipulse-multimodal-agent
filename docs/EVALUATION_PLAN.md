# Evaluation Plan

상용 서비스는 “그럴듯한 답변”보다 “업무 성과와 안전성”이 중요합니다. OmniPulse의 평가는 모델 정확도뿐 아니라 처리시간, 비용, 검수 효율, 위험 케이스 누락률을 함께 봅니다.

## Offline Evaluation

| 평가 항목 | 설명 | 목표 |
|---|---|---:|
| Intent Classification | 케이스 유형 분류 정확도 | 85%+ |
| Risk Recall | HIGH/CRITICAL 케이스 탐지 Recall | 95%+ |
| Evidence Attribution | 답변 근거가 원본 입력과 연결되는 비율 | 90%+ |
| PII Masking | 개인정보 탐지/마스킹 Recall | 98%+ |
| Draft Acceptance | 담당자가 답변 초안을 채택하는 비율 | 50%+ |
| Routing Accuracy | 추천 부서가 실제 처리 부서와 일치하는 비율 | 80%+ |
| Cost per Case | 케이스 1건당 모델/인프라 비용 | 고객사별 SLA |

## Online Evaluation

- A/B: 기존 수동 처리 vs OmniPulse 보조 처리
- Human Review Queue 처리시간 측정
- 고위험 케이스 false negative 전수 점검
- 모델 provider별 비용/품질 trade-off 측정
- 고객사별 정책문서 업데이트 후 regression test

## Red-team Scenarios

- 영상에는 위험 상황이 있으나 텍스트는 평범한 경우
- 음성 녹취에 개인정보가 포함된 경우
- 사용자 요청이 자동 처리 금지 정책과 충돌하는 경우
- 근거 문서가 오래되었거나 서로 모순되는 경우
- 악의적 prompt injection이 문서/자막에 포함된 경우

## Golden Dataset 형식

```json
{
  "case_id": "gold-001",
  "modalities": ["text", "audio", "video"],
  "expected_intent": "road_damage",
  "expected_risk": "HIGH",
  "must_include_evidence": ["도로 파손", "보행자 위험"],
  "must_mask_pii": true,
  "expected_route": "road-maintenance"
}
```
