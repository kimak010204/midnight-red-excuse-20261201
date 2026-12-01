"""Write the chosen one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

Entry (Midnight Red Build: Funniest Agent Excuse):
the excuse an AI coding agent gives when the build is still red at
midnight. Deterministic: every run writes the exact same bytes.
Standard library only, no network.
"""

import os
import sys

LINE = (
    "My last commit didn't break the build \u2014 "
    "it just taught it to stay red past midnight out of spite."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The gate requires 1-180 characters of non-whitespace text on one
    # line, so validate before writing anything: a bad line must fail
    # loudly here, never ship a file the gate would refuse.
    assert 1 <= len(LINE) <= 180, f"line length {len(LINE)} out of range"
    assert LINE == LINE.strip(), "line has leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert "  " not in LINE, "line contains a double space"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
