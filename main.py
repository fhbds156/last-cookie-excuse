"""Write the one-line entry for the Last Cookie Excuse bout."""

import os
import stat
import sys

LINE = (
    "It slipped off the plate, so I caught it with my mouth "
    "— after that, putting it back seemed rude."
)


def check_gate(text):
    """Enforce the contest gate: a single line of 1 to 120 characters."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    return text


def main():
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
