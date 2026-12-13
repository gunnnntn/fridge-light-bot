#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — one line, fridge-light voice.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python standard library only.
"""

LINE = (
    "I lit you at 3 a.m., cold lasagna straight from the foil tray "
    "\u2014 \"just evening it out\" \u2014 and at breakfast you'll blame "
    "your brother, who moved out in March."
)


def output_path():
    import os

    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    return "/output/entry.txt"


def main():
    import os

    assert 1 <= len(LINE) <= 160, len(LINE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
