from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["ok"] is True


def test_text_intake_creates_agent_plan():
    res = client.post(
        "/v1/intake/text",
        json={
            "tenant_id": "demo-public-agency",
            "source": "test",
            "title": "도로 파손 민원",
            "text": "사거리 도로가 파손되어 보행자와 차량이 위험합니다.",
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert body["agent_plan"]["risk_level"] in {"MEDIUM", "HIGH", "CRITICAL"}
    assert body["agent_plan"]["recommended_actions"]
