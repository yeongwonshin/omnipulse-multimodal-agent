from dataclasses import dataclass


@dataclass
class VisionResult:
    caption: str
    objects: list[str]
    events: list[str]
    confidence: float
    keyframes: list[dict]


class MockVisionProvider:
    def analyze_media(self, filename: str, data: bytes) -> VisionResult:
        lowered = filename.lower()
        if any(token in lowered for token in ["road", "pothole", "street", "도로"]):
            caption = (
                "Visible road-surface damage may create a safety risk for vehicles and pedestrians."
            )
            objects = ["road", "vehicle", "damaged area"]
            events = ["infrastructure damage", "safety risk"]
        else:
            caption = f"Operationally relevant visual evidence was extracted from {filename}."
            objects = ["person", "facility", "document or scene"]
            events = ["supporting evidence", "follow-up recommended"]
        return VisionResult(
            caption=caption,
            objects=objects,
            events=events,
            confidence=0.78,
            keyframes=[{"time_ms": 0, "caption": caption}],
        )
