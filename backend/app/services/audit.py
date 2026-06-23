from datetime import datetime, timezone
from typing import Any


def audit_event(event: str, actor: str = "system", **payload: Any) -> dict[str, Any]:
    return {
        "event": event,
        "actor": actor,
        "payload": payload,
        "at": datetime.now(timezone.utc).isoformat(),
    }
