"""MakeFun entry for u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.

Writes a single line (at most 160 characters): the funniest excuse a
Wi-Fi router gives for dropping your call, to entry.txt in the directory
named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = (
    "I dropped your call to give your smart fridge QoS priority on 2.4GHz. "
    "She flirts back; unlike you, she never asks why I'm blinking."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
