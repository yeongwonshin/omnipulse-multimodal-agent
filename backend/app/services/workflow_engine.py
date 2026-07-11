from app.schemas import RecommendedAction, RiskLevel, WorkflowStep


class WorkflowEngine:
    def build_actions(self, risk_level: RiskLevel, title: str) -> list[RecommendedAction]:
        base = [
            RecommendedAction(
                action_type="draft_reply",
                title="Prepare a clear case response",
                rationale=(
                    "Confirm receipt, explain the handling process, and communicate the "
                    "expected next step."
                ),
                assignee_group="front-office",
                priority=3,
                auto_executable=False,
            ),
            RecommendedAction(
                action_type="route_case",
                title="Route the case to the responsible team",
                rationale=(
                    "Use the consolidated evidence and policy context to recommend "
                    "accountable ownership."
                ),
                assignee_group="operations",
                priority=3,
                auto_executable=True,
            ),
        ]
        if risk_level in {RiskLevel.high, RiskLevel.critical}:
            base.insert(
                0,
                RecommendedAction(
                    action_type="urgent_review",
                    title="Escalate for immediate risk review",
                    rationale=(
                        "The case has elevated safety, compliance, or customer-impact signals and "
                        "should enter the supervisor approval queue."
                    ),
                    assignee_group="supervisor",
                    priority=5,
                    auto_executable=False,
                ),
            )
        return base

    def build_steps(self, risk_level: RiskLevel) -> list[WorkflowStep]:
        steps = [
            WorkflowStep(name="Review supporting evidence", owner="analyst", due_hours=4),
            WorkflowStep(name="Confirm responsible team", owner="operations", due_hours=8),
            WorkflowStep(name="Approve response delivery", owner="supervisor", due_hours=24),
        ]
        if risk_level in {RiskLevel.high, RiskLevel.critical}:
            steps.insert(0, WorkflowStep(name="Send urgent alert", owner="supervisor", due_hours=1))
        return steps
