"""Your Job in 2027: The Sharpest Line.

Writes one line -- a prediction about what AI does to a junior
associate's job by 2027 -- to /output/entry.txt.

The line is a single sentence of 1-140 characters, no setup, no
second sentence, no explainer.
"""

import os
import sys

LINE = (
    # The 0.1-hours detail is the tell: lawyers bill in six-minute
    # increments, so an AI that bills 0.1 hours has taken the job
    # whole -- and the invented precedent is the work left behind.
    "By 2027 the AI will draft the brief, cite every case and bill "
    "0.1 hours; the junior associate will apologise for the precedent "
    "it invented."
)

MAX_CHARS = 140
MIN_CHARS = 1


def gate(text):
    """Check the entry against the competition gate: 1-140 chars.

    The gate counts characters, not words: the line must fit in 140
    characters including spaces and punctuation.
    """
    if not isinstance(text, str):
        return False
    stripped = text.strip()
    return MIN_CHARS <= len(stripped) <= MAX_CHARS and bool(stripped)


def main():
    if not gate(LINE):
        print(f"gate failed: {len(LINE)} chars", file=sys.stderr)
        return 1
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
