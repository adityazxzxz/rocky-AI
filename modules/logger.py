from pathlib import Path
from datetime import datetime

LOG_DIR = Path("logs")

LOG_DIR.mkdir(exist_ok=True)


def log(role: str, text: str):

    filename = LOG_DIR / f"{datetime.now():%Y-%m-%d}.log"

    with open(filename, "a", encoding="utf-8") as f:

        f.write(
            f"[{datetime.now():%H:%M:%S}] {role}: {text}\n"
        )