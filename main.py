"""Write the meeting excuse to entry.txt.

The bounty asks for one English sentence of at most 20 words that an
employee could say to their boss after forgetting an important meeting.
The grader reads ``/output/entry.txt`` and requires 1 to 150 UTF-8
characters.

The joke is a punctuality reversal told in three beats. The speaker
does not confess to being late; they claim to have been *too early*.
Beat one sets the false virtue ("so early"), beat two turns it into
the blunder (joining yesterday's meeting by mistake), and beat three
doubles down instead of apologising: they took detailed notes and
left proud. The humour comes from the speaker treating a calendar
error as an achievement, so the line keeps the escalation intact —
earliness, wrong meeting, diligent notes, proud exit — in a single
breath a boss would hear as one spoken excuse.

This script verifies the line against every form rule (and the
three-beat structure above) before writing it, so a broken edit fails
here instead of at the gate. ``MAKEFUN_OUTPUT_DIR`` overrides the
output folder for local runs.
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


def check_beats(text):
    """Raise AssertionError unless the three-beat reversal survives.

    Beat 1 (false virtue): the speaker claims to have been early.
    Beat 2 (the blunder): that earliness lands them in yesterday's
    meeting, and they commit to it by taking notes.
    Beat 3 (the payoff): they leave proud rather than sorry.

    The beats must appear in that order; shuffling them flattens the
    escalation, and dropping any one of them leaves either a plain
    lateness excuse or a brag with no mistake to excuse.
    """
    lowered = text.lower()
    early_at = lowered.find("early")
    meeting_at = lowered.find("yesterday's meeting")
    notes_at = lowered.find("notes")
    proud_at = lowered.find("proud")
    assert early_at != -1, "beat 1 missing: the 'too early' setup is gone"
    assert meeting_at != -1, "beat 2 missing: yesterday's meeting is gone"
    assert notes_at != -1, "beat 2 missing: the diligent notes are gone"
    assert proud_at != -1, "beat 3 missing: the proud exit is gone"
    assert early_at < meeting_at < notes_at < proud_at, (
        "beats out of order: early -> yesterday's meeting -> notes -> proud"
    )
    assert lowered.count("proud") == 1, "proud payoff must land exactly once"


def check_form(text):
    """Raise AssertionError unless the line fits the bounty's form."""
    assert text.strip(), "line must not be blank"
    assert text == text.strip(), "line must not carry outer whitespace"
    assert "  " not in text, "line must not contain double spaces"
    assert "\n" not in text and "\r" not in text, "line must fit on one line"
    assert 1 <= len(text) <= MAX_CHARS, f"line must be 1-{MAX_CHARS} characters"
    assert word_count(text) <= MAX_WORDS, f"line must be at most {MAX_WORDS} words"
    assert word_count(text) >= 8, "line is too thin to carry a joke"
    assert text.endswith("."), "line must end with a full stop"
    # Single sentence: exactly one full stop, and no other sentence
    # terminators that would split the excuse into two statements.
    assert text.count(".") == 1, "line must be a single sentence"
    assert "!" not in text and "?" not in text, "line must stay one calm sentence"
    assert text.count(",") >= 2, "line needs its comma beats to breathe"
    assert text[0].isupper(), "line must open like a spoken sentence"
    encoded = text.encode("utf-8")
    assert len(encoded) <= MAX_CHARS, "line must fit the UTF-8 character budget"
    check_beats(text)


def entry_path():
    """Return where the grader expects the excuse: <output dir>/entry.txt."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def write_entry_atomically(path, payload):
    """Write ``payload`` to ``path`` via a staging file, then verify it.

    The grader may read entry.txt the moment this script exits, so the
    line is first written to a sibling ``.tmp`` file and swapped in
    with os.replace: readers only ever see the old file or the whole
    new one, never a half-written excuse. The read-back assertion
    guards against a short write silently truncating the punchline.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    staging_path = path + ".tmp"
    with open(staging_path, "wb") as staging_file:
        staging_file.write(payload)
    os.replace(staging_path, path)
    with open(path, "rb") as written_file:
        assert written_file.read() == payload, "written line differs from source"


def main():
    check_form(LINE)
    path = entry_path()
    write_entry_atomically(path, LINE.encode("utf-8"))
    print(f"wrote {word_count(LINE)} words / {len(LINE)} chars to {path}")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as err:
        print(f"form check failed: {err}", file=sys.stderr)
        sys.exit(1)
