import json
from datetime import datetime
from pathlib import Path

HISTORY_FILE = Path("data/history.json")


def save_history(summary: str):
    HISTORY_FILE.parent.mkdir(exist_ok=True)

    if HISTORY_FILE.exists():
        history = json.loads(HISTORY_FILE.read_text())
    else:
        history = []

    history.append({
        "timestamp": datetime.now().isoformat(),
        "summary": summary[:500]
    })

    HISTORY_FILE.write_text(json.dumps(history, indent=2))


def load_history():
    if not HISTORY_FILE.exists():
        return []
    return json.loads(HISTORY_FILE.read_text())
