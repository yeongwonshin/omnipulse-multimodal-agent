import json
import urllib.request

API = "http://localhost:8080"


def post_json(path: str, payload: dict) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        API + path,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as res:
        return json.loads(res.read().decode("utf-8"))


def get_json(path: str) -> dict:
    with urllib.request.urlopen(API + path, timeout=10) as res:
        return json.loads(res.read().decode("utf-8"))


if __name__ == "__main__":
    print(get_json("/health"))
    created = post_json(
        "/v1/intake/text",
        {
            "tenant_id": "demo-public-agency",
            "source": "smoke-test",
            "title": "도로 파손 민원",
            "text": "도로 파손으로 보행자와 차량이 위험합니다.",
        },
    )
    print("created case", created["id"], created["agent_plan"]["risk_level"])
    cases = get_json("/v1/cases")
    print("case count", cases["total"])
