from dataclasses import dataclass


@dataclass
class ASRResult:
    transcript: str
    language: str
    confidence: float
    segments: list[dict]


class MockASRProvider:
    def transcribe(self, filename: str, data: bytes) -> ASRResult:
        preview = data[:120].decode("utf-8", errors="ignore").strip()
        transcript = preview or f"음성 파일 {filename}에서 긴급 조치가 필요할 수 있다는 발화가 감지되었습니다."
        return ASRResult(
            transcript=transcript,
            language="ko",
            confidence=0.82,
            segments=[{"start_ms": 0, "end_ms": 5000, "text": transcript[:160]}],
        )
