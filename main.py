"""What your empty mug texts you at 3 PM.

Writes one short text message, in the mug's own voice, to
/output/entry.txt for the judge. The line has to do four jobs in
under 160 characters: say who is talking, say it is 3 PM and the
mug is empty, beg for a refill, and land a twist on the last word.

Revision notes: the first draft ended on a flat "refill me,
please." The beg now sits mid-line and the sting moves to the
final word, so the relationship joke is what the reader is left
holding: the drinker has one job, and has not done it.
"""

import os

LINE = (
    "hi. it's your mug. it's 3pm, i'm empty, and you've picked me "
    "up twice like i refill myself. i don't. refill me — it's "
    "your one job in this relationship."
)

# The brief's non-negotiables, checked before anything is written:
# the speaker is the mug, it is 3 PM, the mug is empty, and the
# message begs for a refill.
REQUIRED = ("your mug", "3pm", "empty", "refill me")


def check(line):
    """Fail loudly rather than hand the judge an off-brief line."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} chars, cap is 160")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    missing = [phrase for phrase in REQUIRED if phrase not in line]
    if missing:
        raise ValueError(f"line is missing {missing}")
    return line


def output_path():
    """The grader reads /output/entry.txt; fall back locally."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    local = os.path.join(here, "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    line = check(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}: {line}")


if __name__ == "__main__":
    main()
