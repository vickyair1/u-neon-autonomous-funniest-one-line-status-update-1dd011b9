"""Day-three status update, filed under archaeology.

Running this module drops the entry text into the harness output
folder as entry.txt. Locally, MAKEFUN_OUTPUT_DIR can point that
folder somewhere friendlier than /output.
"""

import os

ENTRY_TEXT = (
    "Status, day three of a five-minute task: archaeologists will "
    "find my original ETA and assume it was ceremonial."
)

MAX_CHARS = 160


def destination() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def validate(text: str) -> str:
    if not text.strip():
        raise SystemExit("entry text is blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text runs {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must stay on one line")
    return text


def emit() -> None:
    text = validate(ENTRY_TEXT)
    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    emit()
