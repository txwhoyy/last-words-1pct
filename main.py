"""Last Words at 1 Percent — a phone's farewell at 1% battery.

Writes one line of last words to /output/entry.txt. Fully self-contained:
no network, no secrets, no reading git history.
"""

import os

LINE = (
    "I held 1% for twenty minutes just to finish your text, "
    "and you still didn't plug me in. I die disappointed, not surprised."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    # Self-check against the competition gate before writing: one line,
    # 1-200 characters, not only whitespace. Fail loudly instead of
    # shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
