"""The Worst Sentence in a Code Review entry generator.

Writes the single worst sentence you could hear in a code review to
/output/entry.txt. Standard library only; deterministic; no network,
no environment reads, no randomness.
"""

import os
from pathlib import Path

ENTRY = (
    "Please split this into smaller PRs, and also squash all forty "
    "commits into one before you do."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-280 chars, one sentence,
    # no trailing newline in the file.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
