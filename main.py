#!/usr/bin/env python3
"""Write the one-line honest restart popup to entry.txt.

The whole entry is a single plain-text line: a corporate-polite
"Restart Required to Install Updates" notification that accidentally
tells the truth about the moment it chose to appear.
"""

import os
from pathlib import Path

# Final line, tightened under the cap: a polite corporate opener, the
# worst possible moment named out loud, and two buttons that admit
# there was never really a choice.
POPUP_LINE = (
    "Restart required to install updates. Yes, now: your 40 unsaved tabs, "
    "a half-typed email, a document last saved Tuesday. "
    "'Remind me later' is decorative. [Restart now] [Also restart now]"
)

MAX_CHARS = 199


def output_directory():
    """Return where entry.txt belongs.

    The grader points MAKEFUN_OUTPUT_DIR at a writable output folder.
    Without it (a plain local run), fall back to the folder holding
    this script so the committed entry.txt can be regenerated.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main():
    line = POPUP_LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("popup line must be 1..199 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("popup line must be a single line")

    target = output_directory() / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line, encoding="utf-8")
    except OSError:
        # A read-only fallback folder should never crash the run;
        # there is simply nowhere to put the file in that case.
        pass


if __name__ == "__main__":
    main()
