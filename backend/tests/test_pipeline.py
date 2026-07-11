from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def create_case(title: str = "Road damage report") -> dict:
    response = client.post(
        "/v1/intake/text",
        json={
            "tenant_id": "demo-public-agency",
            "source": "test-suite",
            "title": title,
            "text": "A damaged road creates a safety risk for pedestrians and vehicles.",
        },
    )
    assert response.status_code == 200
    return response.json()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["ok"] is True
    assert response.json()["version"] == "1.0.0"


def test_text_intake_creates_agent_plan():
    body = create_case()
    assert body["agent_plan"]["risk_level"] in {"MEDIUM", "HIGH", "CRITICAL"}
    assert body["agent_plan"]["recommended_actions"]
    assert body["agent_plan"]["evidence"]
    assert body["agent_plan"]["answer_draft"]


def test_case_list_supports_search_and_risk_filters():
    title = "Unique loading dock safety incident"
    created = create_case(title)

    response = client.get("/v1/cases", params={"search": "loading dock"})
    assert response.status_code == 200
    assert any(item["id"] == created["id"] for item in response.json()["items"])

    risk = created["agent_plan"]["risk_level"]
    response = client.get("/v1/cases", params={"risk_level": risk})
    assert response.status_code == 200
    assert any(item["id"] == created["id"] for item in response.json()["items"])


def test_workflow_can_be_approved_and_closed():
    created = create_case("Approval and closure workflow test")
    case_id = created["id"]

    approval = client.post(
        f"/v1/workflows/{case_id}/approve",
        json={"approved_by": "Test reviewer", "note": "Evidence verified."},
    )
    assert approval.status_code == 200
    assert approval.json()["status"] == "READY"

    closure = client.post(
        f"/v1/workflows/{case_id}/close",
        json={"closed_by": "Test reviewer", "note": "Case resolved."},
    )
    assert closure.status_code == 200
    closed = closure.json()
    assert closed["status"] == "CLOSED"
    assert all(step["status"] == "COMPLETED" for step in closed["agent_plan"]["workflow_steps"])
    assert closed["audit_trail"][-1]["event"] == "workflow.closed"
