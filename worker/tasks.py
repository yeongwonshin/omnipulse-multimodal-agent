"""Lightweight worker skeleton.

Production version should consume Redis Streams/Celery queues and run heavy ASR/VLM jobs.
This file intentionally stays simple so the repository can run anywhere.
"""

import os
import time


def main() -> None:
    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    print(f"OmniPulse worker started. queue={redis_url}")
    while True:
        print("worker heartbeat: ready for media analysis jobs")
        time.sleep(30)


if __name__ == "__main__":
    main()
