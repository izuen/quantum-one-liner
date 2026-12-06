"""Quantum One-Liner Sprint entry — one funny line from a quantum computer about the logs."""
from os import environ
from pathlib import Path

# Cap is 280 characters, counted on the str itself.

ENTRY = "My quantum computer says it both fixed the bug and introduced three more, and until someone observes the logs, it would like to keep it that way."

def entry_text():
    text = ENTRY.strip()
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) < 1 or len(text) > 280:
        raise ValueError(f"entry length {len(text)} is outside 1..280")
    return text

def run():
    out = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = entry_text()
    out.write_text(body + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(body)} characters")

run()
