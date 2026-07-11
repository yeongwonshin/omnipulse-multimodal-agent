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
                title="High-risk incident handling standard",
                content=(
                    "Cases involving pedestrian safety, infrastructure damage, or accident potential "
                    "receive elevated inspection and response priority."
                ),
                score=0.86,
            ),
            SearchHit(
                doc_id="policy-002",
                title="Personal data protection standard",
                content=(
                    "Phone numbers, email addresses, national identifiers, and other direct identifiers "
                    "must be masked before external processing or response delivery."
                ),
                score=0.80,
            ),
            SearchHit(
                doc_id="guide-001",
                title="Case acknowledgement guide",
                content=(
                    "A case acknowledgement should confirm receipt, identify the responsible team, "
                    "and explain the expected next step."
                ),
                score=0.72,
            ),
        ]

    def search(self, query: str, tenant_id: str, limit: int = 3) -> list[SearchHit]:
        terms = set(query.lower().split())
        ranked = []
        for doc in self.docs:
            overlap = len(terms.intersection(set(doc.content.lower().split())))
            ranked.append(
                SearchHit(
                    doc.doc_id,
                    doc.title,
                    doc.content,
                    min(0.99, doc.score + overlap * 0.02),
                )
            )
        return sorted(ranked, key=lambda hit: hit.score, reverse=True)[:limit]
