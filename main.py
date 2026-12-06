#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Entry for the make.fun bounty "Best One Line of Python"
($$2, https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run.
"""

import os
from pathlib import Path

LINE = "print('\\n'.join('Fizz'*(i%3==0)+'Buzz'*(i%5==0) or str(i) for i in range(1,101)))"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
