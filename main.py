#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun entry.

Writes one honest, checkable prediction to /output/entry.txt: a dated
Bitcoin price band for the end of 2027 plus a concrete claim about how
AI agents will actually settle small invoices by then. The probability
up front is the hedge; the date, the band and the million-invoice count
are what the end of 2027 can prove right or wrong. No moon talk:
the quiet version of the future is the one worth betting on.
"""

import os

ENTRY = (
    "65% chance that by 31 Dec 2027 Bitcoin closes between $90k and "
    "$160k while AI agents settle over a million small invoices in "
    "stablecoins — BTC became savings, not the checkout."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the kit gate: UTF-8 text, 1-200 chars, not only
    whitespace, a single line — plus the brief: Bitcoin, AI agents,
    the year 2027 and an explicit probability hedge."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    lowered = text.lower()
    for needle in ("bitcoin", "ai agents", "2027", "%"):
        if needle not in lowered:
            raise ValueError(f"entry must mention {needle!r}")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
