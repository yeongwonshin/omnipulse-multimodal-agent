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

    def run(
        self,
        tenant_id: str,
        title: str,
        artifacts: list[Artifact],
        evidence: list[Evidence],
    ) -> AgentPlan:
        risk_level, risk_score = score_risk(evidence)
        query = f"{title}\n" + "\n".join(item.claim for item in evidence)
        hits = self.vectorstore.search(query=query, tenant_id=tenant_id)
        policy_context = "\n".join(f"- {hit.title}: {hit.content}" for hit in hits)
        llm_response = self.llm.complete(
            system="You are a multimodal operations intelligence agent.",
            prompt=f"Title: {title}\nEvidence:\n{query}\nPolicies:\n{policy_context}",
        )
        actions = self.workflow.build_actions(risk_level, title)
        steps = self.workflow.build_steps(risk_level)
        policy_notes = [f"Grounded on knowledge source: {hit.title}" for hit in hits]
        review_context = policy_notes if risk_level in {RiskLevel.high, RiskLevel.critical} else []
        requires_review = self.policy.require_human_review(risk_score, review_context)

        answer_draft = (
            "Thank you for submitting this case. We have reviewed the information and supporting "
            "evidence provided. The case will be routed to the responsible team for verification and "
            "the appropriate follow-up action. Any personal information contained in the submitted "
            "materials will be protected during processing."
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
