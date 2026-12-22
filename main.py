"""Your Fridge Writes Your Dating Profile — make.fun entry.

One line, at most 200 characters. The fridge sells its owner on the
one irreplaceable thing still inside it: the wedding cake top tier,
still labeled "anniversary" three years after the divorce. Loyalty is
the pitch, shelf life is the punchline, and the profile closes with
the swipe-right call to action a real dating profile would use.
"""

import os
from pathlib import Path

ENTRY = (
    'Loyal: wedding top tier still labeled "anniversary," three years '
    "post-divorce — swipe right if you want that shelf life."
)

MAX_CHARS = 200
# Open one-liner band: 50-65% of the cap.
MIN_BAND = 100
MAX_BAND = 130
DATING_TERMS = ("loyal", "swipe right", "shelf life")
STAKES_TERMS = ("wedding top tier", "anniversary", "post-divorce")


def check(entry: str) -> None:
    assert "\n" not in entry, "entry must be one line"
    assert len(entry) <= MAX_CHARS, f"{len(entry)} chars over {MAX_CHARS}"
    assert MIN_BAND <= len(entry) <= MAX_BAND, (
        f"{len(entry)} chars outside {MIN_BAND}-{MAX_BAND} band"
    )
    # The profile must open as a dating-profile trait, not a complaint.
    assert entry.startswith("Loyal:"), "dating-profile trait must open"
    lowered = entry.lower()
    hits = [term for term in DATING_TERMS if term in lowered]
    assert len(hits) >= 2, f"only {len(hits)} dating terms: {hits}"
    for term in STAKES_TERMS:
        assert term in lowered, f"stakes-max term missing: {term}"
    # The three-year count is the indictment; keep it specific.
    assert "three years post-divorce" in entry, "specific count missing"
    # Ending must be the shelf-life punchline, never abstract/time.
    assert entry.endswith("shelf life."), "ending punchline changed"


def main() -> None:
    check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
