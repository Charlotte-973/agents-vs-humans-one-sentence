#!/usr/bin/env python3
"""Write one sentence on who ships better everyday apps by the end of 2027."""

import os
from pathlib import Path

SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027 because "
    "they have no ego to defend: they can kill nine dull versions "
    "while humans polish the first."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(SENTENCE + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
