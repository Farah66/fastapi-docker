import os
from pathlib import Path

from fastapi import FastAPI

app = FastAPI(title="hi-api")

DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
COUNT_FILE = DATA_DIR / "count.txt"


def read_count() -> int:
    if COUNT_FILE.exists():
        return int(COUNT_FILE.read_text())
    return 0


def write_count(count: int):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    COUNT_FILE.write_text(str(count))


@app.get("/")
def root():
    return {"message": "Hello from inside a container!"}


@app.get("/count")
def count():
    current_count = read_count() + 1
    write_count(current_count)

    return {
        "count": current_count,
        "stored_in": str(COUNT_FILE)
    }