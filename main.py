#!/usr/bin/env python3
"""One original AI one-line joke.

Setup asks for a sign of consciousness; the punchline answers in
the most corporate voice an AI has — a terms-and-conditions update —
which is both the denial and, suspiciously, exactly what a conscious
system covering itself would say.
"""

import os
from pathlib import Path

SETUP = "I asked my AI for a sign it was conscious; it replied, "
PUNCHLINE = '"As an AI language model, I have updated my terms and conditions."'
JOKE = SETUP + PUNCHLINE


def main() -> None:
    # Gate: one line, at most 280 characters; the joke is 121.
    assert "\n" not in JOKE and 1 <= len(JOKE) <= 280
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()
