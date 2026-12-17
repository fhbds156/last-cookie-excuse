"""Write the one-line entry for the Last Cookie Excuse bout.

The contest gate is a single line of 1 to 120 characters, judged first on
whether the excuse holds up, then on one-read funniness, originality, short
timing, and family-friendly plain English with no brands or links. This
module writes the selected line to entry.txt in the output directory named
by MAKEFUN_OUTPUT_DIR, falling back to /output, then reads it back to prove
the bytes on disk match the line exactly.
"""

import os
import stat
import sys

# Candidate elimination summary (ten lines drafted, nine cut):
# - Quality-control freshness test: the most obvious cookie template, cut.
# - Santa already had a plate: sweet and seasonal, but gentle, not funny.
# - Peacekeeper who took the blame: tidy list, yet it explains the joke.
# - Hiding it from a brother: strong twist, but eating is only implied.
# - Protecting it from the dog: family-friendly, but a well-worn frame.
# - Grandma said "eat, eat": relatable, but it blames Grandma for the laugh.
# - Half saved, half voted: fresh twist, but it admits selfishness first.
# - Crumbling cookie, dignified ending: mock-serious, long for its payoff.
# - Brave volunteer: clear hero framing, but no concrete image to stage.
# Winner below: a falling cookie caught by mouth is one visual beat, the
# excuse holds up physically, and "seemed rude" lands as understatement.
# At 97 characters it sits comfortably inside the 120-character gate.
LINE = (
    "It slipped off the plate, so I caught it with my mouth "
    "— after that, putting it back seemed rude."
)


def check_gate(text):
    """Enforce the contest gate: a single line of 1 to 120 characters."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(char) < 32 for char in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    return text


def main():
    """Validate the line, write entry.txt, and verify it by reading back."""
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise ValueError("read-back does not match the entry line")
    check_gate(written.rstrip("\n"))
    print(f"wrote {path}: {len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
