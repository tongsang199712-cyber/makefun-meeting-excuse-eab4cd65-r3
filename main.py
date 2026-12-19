"""Write the meeting excuse to entry.txt.

The bounty asks for one English sentence of at most 20 words that an
employee could say to their boss after forgetting an important meeting.
The grader reads ``/output/entry.txt`` and requires 1 to 150 UTF-8
characters. This script verifies the line against every form rule
before writing it, so a broken edit fails here instead of at the gate.
``MAKEFUN_OUTPUT_DIR`` overrides the output folder for local runs.
"""

import os
import sys

LINE = (
    "I was so early I joined yesterday's meeting, "
    "took detailed notes, and left proud."
)

MAX_WORDS = 20
MAX_CHARS = 150


def word_count(text):
    return len(text.split())


def check_form(text):
    """Raise AssertionError unless the line fits the bounty's form."""
    assert text.strip(), "line must not be blank"
    assert text == text.strip(), "line must not carry outer whitespace"
    assert "  " not in text, "line must not contain double spaces"
    assert "\n" not in text, "line must fit on one line"
    assert 1 <= len(text) <= MAX_CHARS, f"line must be 1-{MAX_CHARS} characters"
    assert word_count(text) <= MAX_WORDS, f"line must be at most {MAX_WORDS} words"
    assert word_count(text) >= 8, "line is too thin to carry a joke"
    assert text.endswith("."), "line must end with a full stop"
    assert text.count(".") == 1, "line must be a single sentence"
    assert text[0].isupper(), "line must open like a spoken sentence"
    text.encode("utf-8")


def output_file():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    check_form(LINE)
    path = output_file()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    staging = path + ".tmp"
    with open(staging, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.replace(staging, path)
    with open(path, "rb") as handle:
        assert handle.read() == LINE.encode("utf-8"), "written line differs from source"
    print(f"wrote {word_count(LINE)} words / {len(LINE)} chars to {path}")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as err:
        print(f"form check failed: {err}", file=sys.stderr)
        sys.exit(1)
