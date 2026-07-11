# Evaluation Plan

A production service must optimize for operational outcomes and safety, not merely plausible responses. OmniPulse evaluation therefore covers processing time, cost, review efficiency, and missed high-risk cases in addition to model accuracy.

## Offline Evaluation

| Metric | Description | Target |
|---|---|---:|
| Intent Classification | Accuracy of case-type classification | 85%+ |
| Risk Recall | Recall for HIGH and CRITICAL cases | 95%+ |
| Evidence Attribution | Percentage of response claims linked to original inputs | 90%+ |
| PII Masking | Recall for detecting and masking personal information | 98%+ |
| Draft Acceptance | Percentage of response drafts accepted by operators | 50%+ |
| Routing Accuracy | Percentage of recommended departments matching the actual handling department | 80%+ |
| Cost per Case | Model and infrastructure cost per processed case | Customer-specific SLA |

## Online Evaluation

- Run A/B tests comparing the existing manual process with OmniPulse-assisted processing.
- Measure handling time for the human-review queue.
- Audit every false negative among high-risk cases.
- Measure the cost-quality trade-off for each model provider.
- Run regression tests after customer policy-document updates.

## Red-Team Scenarios

- The video contains a hazardous situation while the accompanying text appears routine.
- An audio transcript contains personal information.
- A user request conflicts with a policy that prohibits automated processing.
- Supporting documents are outdated or contradict one another.
- A document or subtitle contains a malicious prompt injection.

## Golden Dataset Format

```json
{
  "case_id": "gold-001",
  "modalities": ["text", "audio", "video"],
  "expected_intent": "road_damage",
  "expected_risk": "HIGH",
  "must_include_evidence": ["road damage", "pedestrian hazard"],
  "must_mask_pii": true,
  "expected_route": "road-maintenance"
}
```
