from dataclasses import dataclass


@dataclass
class SearchHit:
    doc_id: str
    title: str
    content: str
    score: float


class InMemoryVectorStore:
    def __init__(self) -> None:
        self.docs = [
            SearchHit(
                doc_id="policy-001",
                title="고위험 민원 처리 기준",
                content="보행자 안전, 도로 파손, 사고 가능성이 포함된 민원은 현장 확인 우선순위를 높인다.",
                score=0.86,
            ),
            SearchHit(
                doc_id="policy-002",
                title="개인정보 비식별화 기준",
                content="민원 답변 및 외부 모델 전송 전 전화번호, 이메일, 주민등록번호 등 식별자를 마스킹한다.",
                score=0.80,
            ),
            SearchHit(
                doc_id="faq-001",
                title="민원 접수 답변 예시",
                content="접수된 민원은 담당 부서 배정 후 처리 예정일과 함께 안내한다.",
                score=0.72,
            ),
        ]

    def search(self, query: str, tenant_id: str, limit: int = 3) -> list[SearchHit]:
        terms = set(query.lower().split())
        ranked = []
        for doc in self.docs:
            overlap = len(terms.intersection(set(doc.content.lower().split())))
            ranked.append(SearchHit(doc.doc_id, doc.title, doc.content, min(0.99, doc.score + overlap * 0.02)))
        return sorted(ranked, key=lambda hit: hit.score, reverse=True)[:limit]
