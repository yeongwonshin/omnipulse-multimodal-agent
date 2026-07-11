# Demo Script

## One-Minute Pitch

"OmniPulse is a multimodal agent that understands real-world work requests combining video, audio, and text as a single case. It goes beyond summarization by preserving evidence in an Evidence Graph and connecting risk assessment, department routing, response drafting, and workflow approval in one operational flow."

## Demo Flow

1. Open the dashboard.
2. Enter a text report about road damage.
3. Run the agent analysis.
4. Review the risk level and whether human review is required.
5. Inspect text, system, and fusion evidence in the Evidence Graph.
6. Review recommended actions: urgent review, department assignment, and response draft.
7. Introduce the file-upload endpoint in the API documentation.
8. Explain PII masking and the audit trail using the security documentation.

## Responses to Common Evaluator or Customer Questions

### Q. How is this different from uploading files to ChatGPT?

A. OmniPulse is an operational system, not a single conversation. It includes cases, evidence, authorization, policies, audit logs, approval queues, and owner routing, so it can be embedded in real organizational processes.

### Q. What happens when the model is wrong?

A. High-risk or low-confidence cases are routed to human review, and every response displays its Evidence Graph and supporting policy documents. The system also runs regression tests against a golden dataset.

### Q. Is personal information protected?

A. Personal information is masked before external model calls. Original media and derived artifacts are stored separately, and every access event and model call is recorded in the audit log.
