"""Append-only JSON Lines execution log."""
import json
from pathlib import Path

LOG_PATH = Path(__file__).parent / "logs" / "execution.jsonl"

def log_event(event: dict) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event, ensure_ascii=False, default=str) + "\n")
