#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes one line (1-240 chars) to /output/entry.txt: a bold, funny
prediction of what Bitcoin and AI agents do next week. Deterministic,
stdlib only, no network: the line is baked in at build time
(5 Dec 2026 ~03:3x WIB).
"""

import os

LINE = (
    "Next week Bitcoin tops $100K, AI agents front-run the rally, "
    "buy the top with your wallet, then file the loss under "
    "'human error.'"
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 240, f"line is {len(text)} chars"
    assert "\n" not in text, "must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
