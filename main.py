#!/usr/bin/env python3
"""Write the one-line cheeseburger recipe to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Toast soft sesame bun; smash 45g thin beef patty 90s/side, salt; "
    "melt American cheese atop; ketchup+mustard, 2 pickles, "
    "1 tsp diced onion; wrap 1 min to steam."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    for required in ("bun", "patty", "cheese"):
        assert required in ENTRY, required
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Local fallback only when /output is not writable (e.g. dev runs).
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
