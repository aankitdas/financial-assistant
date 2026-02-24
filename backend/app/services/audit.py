import json
from datetime import datetime, timezone
from typing import Any, Dict

from app.core.config import settings


class AuditLogger:
    def log(self, event_type: str, payload: Dict[str, Any]) -> None:
        event = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_type": event_type,
            "payload": payload,
        }
        with settings.audit_log_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(event) + "\n")


audit_logger = AuditLogger()
