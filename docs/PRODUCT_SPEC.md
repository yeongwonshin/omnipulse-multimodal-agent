# Product Specification

## Product Name

**OmniPulse Multimodal Agent**

## One-Line Description

A multimodal agent SaaS platform that understands video, audio, and text together, automatically analyzes complex operational cases, and connects evidence-based decisions to executable workflows.

## Primary Customers

| Customer Segment | Pain Point | OmniPulse Value |
|---|---|---|
| Public-sector complaint teams | Photos, videos, calls, and text are fragmented, delaying case handling | Automated complaint classification, risk scoring, and department routing |
| Contact centers and customer-support organizations | Call recordings, chat logs, and image evidence are managed separately | Issue summaries, response drafts, and compensation/refund policy checks |
| Facility and safety-management companies | Field videos and reports require manual review | Hazard detection, urgent alerts, and traceable action history |
| Education and content companies | Lectures, meetings, and documents require manual summarization | Multimodal summaries, action items, and knowledge-base creation |

## Core User Scenarios

### 1. Automated Complaint Intake

When a user uploads a video, recording, and written complaint, the agent performs the following steps:

1. Extract scenes, objects, location clues, and hazard signals from the video.
2. Extract speech content, sentiment or urgency, and keywords from the audio.
3. Extract intent, requested actions, addresses, times, and involved entities from the text.
4. Combine all supporting evidence in an Evidence Graph.
5. Recommend the responsible department and priority.
6. Generate a response draft and indicate whether an on-site response is required.

### 2. Customer-Support Automation

When a customer uploads a product-failure video and a support-call recording is added, the agent identifies the product category and failure symptoms, retrieves warranty policies and similar cases, and generates a draft explaining refund, replacement, or repair options.

### 3. Field Safety Inspection

The agent analyzes inspection video, worker voice notes, and checklists together to estimate the likelihood of safety violations and determine whether immediate action is required.

## Product Modules

| Module | Description |
|---|---|
| Intake Hub | Collects multichannel input from web, API, email, call center, and mobile sources |
| Media Processor | Performs ASR, OCR, vision analysis, and video-scene analysis |
| Evidence Graph | Structures source-specific evidence along a shared timeline |
| Knowledge RAG | Retrieves manuals, regulations, FAQs, and historical cases |
| Agent Orchestrator | Performs reasoning, planning, tool calls, and workflow generation |
| Policy Guard | Checks personal information, prohibited content, regulatory constraints, and authorization |
| Workflow Engine | Handles routing, notifications, ticket creation, and approval queues |
| Ops Dashboard | Supports operator review, case tracking, KPIs, and audit logs |

## Monetization Model

- Starter: KRW 490,000 per month, up to 2,000 cases, one department.
- Team: KRW 1,990,000 per month, up to 20,000 cases, including department routing and a knowledge base.
- Enterprise: annual contract with SSO, on-premises deployment, dedicated models, and long-term audit-log retention.
- Usage add-on: per-minute video/audio processing and premium VLM usage.

## Core KPIs

- Reduction in average case-handling time.
- Automated classification accuracy.
- Human-review rate.
- Response-draft acceptance rate.
- Recall for urgent cases.
- Model-call cost per case.
- Customer or citizen satisfaction.
