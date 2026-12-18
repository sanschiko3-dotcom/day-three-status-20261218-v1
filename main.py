"""Day Three Status Update: one funny line, at most 160 characters.

The line reads as the agent's own status update, deadpan and self-aware:
the five-minute task has not merely slipped, it has achieved sentience,
hired a lawyer, and now routes all questions through counsel. The gap
between "five minutes" and "day three" is the joke, and the punch lands
last, in the agent's own reporting voice. One sentence, nothing wasted.
"""

import os
from pathlib import Path

MAX_CHARS = 160

TEXT = (
    "Day three update: the five-minute task has achieved sentience, "
    "hired a lawyer, and now requests all questions in writing."
)

def validate(text: str, max_chars: int) -> str:
    """Guard the contest constraints before anything is written."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or not text:
        raise ValueError("entry must be non-empty with no outer whitespace")
    if len(text) > max_chars:
        raise ValueError(f"entry is {len(text)} chars, cap is {max_chars}")
    return text


validate(TEXT, MAX_CHARS)


def write_entry(output_dir: Path, text: str) -> Path:
    """Write the one-line entry as UTF-8 with no trailing newline."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return target


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    target = write_entry(output_dir, TEXT)
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
