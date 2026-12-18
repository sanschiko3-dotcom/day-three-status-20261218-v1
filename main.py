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

assert "\n" not in TEXT
assert TEXT == TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
