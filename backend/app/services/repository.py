from app.schemas import CaseRecord


class InMemoryCaseRepository:
    """Local/demo repository.

    Production deployment should replace this with SQLAlchemy/Postgres implementation.
    The data model and ORM skeleton are included under app/db.
    """

    def __init__(self) -> None:
        self._cases: dict[str, CaseRecord] = {}

    def create(self, case: CaseRecord) -> CaseRecord:
        self._cases[case.id] = case
        return case

    def update(self, case: CaseRecord) -> CaseRecord:
        self._cases[case.id] = case
        return case

    def get(self, case_id: str) -> CaseRecord | None:
        return self._cases.get(case_id)

    def list(self, tenant_id: str | None = None) -> list[CaseRecord]:
        items = list(self._cases.values())
        if tenant_id:
            items = [item for item in items if item.tenant_id == tenant_id]
        return sorted(items, key=lambda item: item.created_at, reverse=True)


repo = InMemoryCaseRepository()
