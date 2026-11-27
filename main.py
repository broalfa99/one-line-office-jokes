#!/usr/bin/env python3
"""One-Line Office Jokes entry (make.fun, sponsor markk).

Writes a single original one-line joke about office life to
/output/entry.txt, exactly as the competition's gate requires:
UTF-8 text, 1 to 199 characters, not only whitespace, one line.

The joke: in the daily stand-up, the ritual phrase "no blockers" is
said while staring at the blocker — who is running the meeting.
Setup names a familiar office ritual; the punchline lands in the
final words, when the blocker turns out to be the person chairing
the stand-up itself.
"""

import os
from pathlib import Path

JOKE = "In today's stand-up I said 'no blockers' while staring directly at the blocker, who was running the meeting."


def main() -> None:
    # Enforce the competition's gate locally: 1 to 199 characters.
    assert 1 <= len(JOKE) <= 199, f"joke is {len(JOKE)} chars, gate needs 1-199"
    assert JOKE.strip(), "joke must not be only whitespace"
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be a single line"
    JOKE.encode("utf-8")  # must be valid UTF-8
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")
    print(f"Wrote {len(JOKE)} characters to {out}")


if __name__ == "__main__":
    main()
