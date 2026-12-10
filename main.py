"""Write the chosen letter to the make.fun entry file."""

import os
import sys
from pathlib import Path

TEXT = (
    "The bus pulled off before the confirmation came. I'd checked the first half "
    "of the address and trusted the rest. The ticket in my coat is from that day; "
    "it still turns up in winter. I use the whole address now. You sent me the whole "
    "screenshot, so you're ahead of me."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
