#!/usr/bin/env python3
"""Your pillow texts you at midnight: one line, ending in a period.

Design notes (why this line, against a field of drool, snoring,
cool-side flipping and neck-pain complaints):

* The angle is derivative, not the obvious one. The pillow is not
  complaining about being slept on; it is a witness with leverage.
  It knows what happened at 3:07 a.m., it watched the evidence get
  flipped over, and it is naming its price for silence -- a washed
  case, the one thing a real pillow would actually ask for.
* Every detail is concrete and only a pillow could send it: the
  left corner (where the crying happened), the exact time, the
  flip that every sleeper does to hide the damp patch, and the
  unwashed case as the ransom. Swap in a mattress or a blanket
  and the joke breaks, which is what the brief rewards.
* The twist lands in the last beat. The first clause is tender,
  the second is an accusation, and the closing clause turns the
  whole text into a negotiation; the final period is the snap.
* It stays well inside the 140-character gate so the joke reads
  in one shot, the way a midnight text should.

The program writes the line to /output/entry.txt and asserts the
gate conditions (1-140 characters, one line, ends with a period)
before writing, so a future edit cannot silently break them.
"""

import os

LINE = (
    "You cried into my left corner at 3:07 a.m., then flipped me over "
    "like evidence; wash the case and I stay silent."
)


def check(text: str) -> str:
    """Validate the line against the gate and the brief, then return it.

    Gate: UTF-8 text of 1 to 140 characters, not only whitespace.
    Brief: one short funny line, the midnight text from your own
    pillow, finishing with a period. The checks are deliberately
    stricter than the gate -- a single line with no leading or
    trailing space -- because the judge is shown the text exactly
    as written and a stray blank line would blunt the punchline.
    """
    assert text == text.strip() and text, "no padding, not blank"
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, gate cap is 140"
    assert "\n" not in text, "must be one line"
    assert text.endswith("."), "must finish with a period"
    return text


def main() -> None:
    text = check(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
