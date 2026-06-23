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
        if any(token in lowered for token in ["road", "pothole", "도로"]):
            caption = "도로 표면 파손과 보행자/차량 통행 위험 가능성이 보입니다."
            objects = ["도로", "차량", "파손 구역"]
            events = ["시설물 파손", "안전 위험"]
        else:
            caption = f"{filename}에서 업무 판단에 필요한 시각적 단서가 추출되었습니다."
            objects = ["사람", "시설물", "문서 또는 장면"]
            events = ["상황 증거", "추가 확인 필요"]
        return VisionResult(
            caption=caption,
            objects=objects,
            events=events,
            confidence=0.78,
            keyframes=[{"time_ms": 0, "caption": caption}],
        )
