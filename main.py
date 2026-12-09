"""Entry for make.fun bounty "One Line, One Excuse: The AI Runs Late".

Writes a single original one-line excuse from an AI assistant for being
late to work, validated against the bounty gate (UTF-8 text, 1-140
characters, exactly one sentence), to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output), mode 0644. Stdlib only, no network, no input files.
"""

import os
import re
import sys

LINE = (
    "Sorry I'm late, my calendar invited me to a meeting called "
    "'Be On Time' and I spent 45 minutes trying to decline it."
)

MAX_CHARS = 140


def sentence_count(text):
    """Count sentences by sentence-ending punctuation (. ! ?)."""
    return len(re.findall(r"[.!?]", text))


def validate(text):
    """Check the line against the bounty gate; return a list of problems."""
    problems = []
    if not text or not text.strip():
        problems.append("line is empty or whitespace only")
    if len(text) > MAX_CHARS:
        problems.append(
            "line is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if sentence_count(text) != 1:
        problems.append(
            "line has %d sentences, expected exactly 1" % sentence_count(text)
        )
    if "\n" in text.strip():
        problems.append("line must be a single line")
    return problems


def main():
    # Validate the exact content that will land in entry.txt, trailing
    # newline included, so the gate check matches the file byte for byte.
    content = LINE + "\n"
    problems = validate(content)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    os.chmod(out_path, 0o644)
    print("wrote %s (%d chars)" % (out_path, len(content)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
