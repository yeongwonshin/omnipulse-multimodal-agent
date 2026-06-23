from app.providers.llm import MockLLMProvider
from app.providers.vectorstore import InMemoryVectorStore
from app.schemas import AgentPlan, Artifact, Evidence, RiskLevel
from app.services.policy_guard import PolicyGuard
from app.services.risk_scoring import score_risk
from app.services.workflow_engine import WorkflowEngine


class AgentOrchestrator:
    def __init__(self) -> None:
        self.llm = MockLLMProvider()
        self.vectorstore = InMemoryVectorStore()
        self.policy = PolicyGuard()
        self.workflow = WorkflowEngine()

    def run(self, tenant_id: str, title: str, artifacts: list[Artifact], evidence: list[Evidence]) -> AgentPlan:
        risk_level, risk_score = score_risk(evidence)
        query = f"{title}\n" + "\n".join(item.claim for item in evidence)
        hits = self.vectorstore.search(query=query, tenant_id=tenant_id)
        policy_context = "\n".join(f"- {hit.title}: {hit.content}" for hit in hits)
        llm_response = self.llm.complete(
            system="You are a commercial multimodal operations agent.",
            prompt=f"Title: {title}\nEvidence:\n{query}\nPolicies:\n{policy_context}",
        )
        actions = self.workflow.build_actions(risk_level, title)
        steps = self.workflow.build_steps(risk_level)
        policy_notes = [f"Grounded on knowledge doc: {hit.title}" for hit in hits]
        requires_review = self.policy.require_human_review(risk_score, policy_notes if risk_level in {RiskLevel.high, RiskLevel.critical} else [])

        answer_draft = (
            "안녕하세요. 접수해주신 내용은 확인되었습니다. 첨부된 자료와 입력 내용을 종합한 결과, "
            "담당 부서 검토 및 필요한 경우 현장/추가 확인 절차가 진행될 예정입니다. "
            "처리 과정에서 개인정보가 포함된 자료는 비식별화하여 안전하게 관리하겠습니다."
        )
        return AgentPlan(
            case_summary=llm_response.text,
            risk_level=risk_level,
            confidence=round((risk_score + llm_response.confidence) / 2, 3),
            requires_human_review=requires_review,
            recommended_actions=actions,
            workflow_steps=steps,
            evidence=evidence,
            answer_draft=answer_draft,
            policy_notes=policy_notes,
        )
