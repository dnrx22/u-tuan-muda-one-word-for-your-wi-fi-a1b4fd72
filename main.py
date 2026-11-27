"""One Word for Your Wi-Fi: Ghosting.

The word describes a Wi-Fi network that vanishes the moment you
actually need it -- present in the list, gone when it matters.
Written with Python 3 standard library only. Deterministic: no
network, no clock, no randomness.
"""

import os

WORD = "Ghosting"


def validate(word):
    """Check the entry word is a single alphabetic word, nothing else."""
    if not word:
        raise ValueError("word must not be empty")
    if word != word.strip():
        raise ValueError("word must have no leading or trailing whitespace")
    if len(word.split()) != 1:
        raise ValueError("word must be exactly one word")
    if not word.isalpha():
        raise ValueError("word must contain letters only")
    if not word.isascii():
        raise ValueError("word must contain ASCII letters only")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in word):
        raise ValueError("word must not contain control characters")
    return word


def main():
    word = validate(WORD)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    with open(path, "rb") as f:
        written = f.read()
    if written != word.encode("utf-8"):
        raise ValueError("written entry.txt does not match the word exactly")
    print(word)


if __name__ == "__main__":
    main()
