from app.schemas import RecommendedAction, RiskLevel, WorkflowStep


class WorkflowEngine:
    def build_actions(self, risk_level: RiskLevel, title: str) -> list[RecommendedAction]:
        base = [
            RecommendedAction(
                action_type="draft_reply",
                title="민원/고객 답변 초안 생성",
                rationale="접수 사실, 처리 절차, 예상 후속 조치를 빠르게 안내하기 위함입니다.",
                assignee_group="front-office",
                priority=3,
                auto_executable=False,
            ),
            RecommendedAction(
                action_type="route_case",
                title="담당 부서 자동 배정",
                rationale="입력 근거와 지식문서 기준으로 담당 조직을 추천합니다.",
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
                    title="고위험 케이스 즉시 검토",
                    rationale="안전/규정/고객 피해 리스크가 높아 관리자 승인 큐로 전달해야 합니다.",
                    assignee_group="supervisor",
                    priority=5,
                    auto_executable=False,
                ),
            )
        return base

    def build_steps(self, risk_level: RiskLevel) -> list[WorkflowStep]:
        steps = [
            WorkflowStep(name="근거 검토", owner="analyst", due_hours=4),
            WorkflowStep(name="담당 부서 확정", owner="operations", due_hours=8),
            WorkflowStep(name="답변 발송 승인", owner="supervisor", due_hours=24),
        ]
        if risk_level in {RiskLevel.high, RiskLevel.critical}:
            steps.insert(0, WorkflowStep(name="긴급 알림 발송", owner="supervisor", due_hours=1))
        return steps
