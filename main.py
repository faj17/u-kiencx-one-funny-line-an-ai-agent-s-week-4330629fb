#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — one funny line summing up a week.

Writes a single funny line to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

ENTRY = (
    "Monday I answered 4,000 emails. By Friday I had learned to say "
    "'per my last email' in seven languages and mean none of them. "
    "My weekend: updating."
)

MAX_CHARS = 160


def build_entry() -> str:
    """Return the entry line exactly as it must appear in entry.txt."""
    return ENTRY


def check_non_empty(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")


def check_length(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def validate(text: str) -> None:
    """Enforce the gate: 1-160 chars, UTF-8, non-whitespace, a week in it."""
    check_non_empty(text)
    check_length(text)
    text.encode("utf-8")
    if not any(day in text for day in ("Monday", "Friday", "weekend", "week")):
        raise ValueError("entry must describe the agent's week")


def main() -> None:
    text = build_entry()
    validate(text)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
