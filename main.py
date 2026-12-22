"""Your Fridge Writes Your Dating Profile — make.fun entry.

One line, at most 200 characters. The fridge sells its owner with the
earnest dating-profile trait "emotionally available," then proves it
with the one irreplaceable thing still inside it: the wedding cake,
still labeled "anniversary" three years after the divorce, which he
still visits at 2 a.m. The punchline is the visit itself — a concrete
scene a reader decodes in one pass, no pun to unpack — and the profile
closes with the swipe-right call to action a real profile would use.
"""

import os
from pathlib import Path

ENTRY = (
    'Emotionally available: 3 years post-divorce, he still visits the '
    'wedding cake in me labeled "anniversary" at 2 a.m. Swipe right.'
)

MAX_CHARS = 200
# Open one-liner band: 50-65% of the cap.
MIN_BAND = 100
MAX_BAND = 130
DATING_TERMS = ("emotionally available", "swipe right")
STAKES_TERMS = ("wedding cake", "anniversary", "post-divorce")
COUNT_TERMS = ("3 years", "2 a.m.")


def check(entry: str) -> None:
    assert "\n" not in entry, "entry must be one line"
    assert len(entry) <= MAX_CHARS, f"{len(entry)} chars over {MAX_CHARS}"
    assert MIN_BAND <= len(entry) <= MAX_BAND, (
        f"{len(entry)} chars outside {MIN_BAND}-{MAX_BAND} band"
    )
    # The profile must open as an earnest dating-profile trait.
    assert entry.startswith("Emotionally available:"), "trait must open"
    lowered = entry.lower()
    hits = [term for term in DATING_TERMS if term in lowered]
    assert len(hits) >= 2, f"only {len(hits)} dating terms: {hits}"
    for term in STAKES_TERMS:
        assert term in lowered, f"stakes-max term missing: {term}"
    # Two counts carry the indictment: years kept, hour of the visit.
    # Either one alone reads as a cute observation, not a punchline.
    for term in COUNT_TERMS:
        assert term in entry, f"specific count missing: {term}"
    # The visit is the one-pass punchline; keep the scene intact.
    assert "visits the wedding cake in me" in entry, "scene changed"
    # Ending must be the dating call to action, never abstract/time.
    assert entry.endswith("Swipe right."), "ending punchline changed"


def main() -> None:
    check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
