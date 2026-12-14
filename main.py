"""Name a Tiny Holiday for Today — one tiny invented holiday, <=140 chars.

The holiday: Sock Reunion Day. Everyone owns one sock whose partner vanished
into the laundry void; today it gets introduced to a total stranger, and the
mismatch is not a failure but the dress code. No props, no partner, no
weather — anyone can celebrate it in a minute, today.
"""

import os
from pathlib import Path

ENTRY = (
    "Sock Reunion Day: introduce your loneliest sock to a total stranger "
    "— mismatched is the dress code."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the judge reads the file exactly as written.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
