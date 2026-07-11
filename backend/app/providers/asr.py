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
        transcript = preview or (
            f"The audio file {filename} contains statements that may require "
            "prompt operational review."
        )
        return ASRResult(
            transcript=transcript,
            language="auto",
            confidence=0.82,
            segments=[{"start_ms": 0, "end_ms": 5000, "text": transcript[:160]}],
        )
