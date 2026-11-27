"""Replace the email line on the profile-details card with a location line.

The card generator shows the GitHub public email when one is set. A long
address runs past the left column and overlaps the contributions chart, so
this swaps the envelope icon and the address for the location pin and text.

Usage: python fix-profile-card.py "<location>" <svg> [<svg> ...]
"""

import re
import sys

LOCATION_ICON = (
    "M11.536 3.464a5 5 0 010 7.072L8 14.07l-3.536-3.535a5 5 0 117.072-7.072v.001z"
    "m1.06 8.132a6.5 6.5 0 10-9.192 0l3.535 3.536a1.5 1.5 0 002.122 0l3.535-3.536z"
    "M8 9a2 2 0 100-4 2 2 0 000 4z"
)

EMAIL_TEXT = re.compile(
    r'(<text [^>]*--gpsc-i: (\d+);[^>]*>)[^<>\s]+@[^<>\s]+(</text>)'
)


def fix(svg: str, location: str) -> str:
    match = EMAIL_TEXT.search(svg)
    if not match:
        return svg
    index = match.group(2)
    svg = svg[: match.start()] + match.group(1) + location + match.group(3) + svg[match.end():]
    icon = re.compile(
        r'(<g class="gpsc-item" style="--gpsc-i: ' + index
        + r';"><g [^>]*><path fill-rule="evenodd" d=")[^"]*(")'
    )
    return icon.sub(lambda m: m.group(1) + LOCATION_ICON + m.group(2), svg, count=1)


def main() -> None:
    location = sys.argv[1]
    for path in sys.argv[2:]:
        with open(path, encoding="utf-8") as f:
            original = f.read()
        updated = fix(original, location)
        if updated != original:
            with open(path, "w", encoding="utf-8") as f:
                f.write(updated)
            print(f"replaced email line in {path}")


if __name__ == "__main__":
    main()
