"""The Easiest Bounty in the World — entry.

Writes exactly one word to ``entry.txt`` inside the output directory
given by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

The word: Defenestration — the act of throwing someone, or something,
out of a window. A formal, five-syllable Latinate word for an undignified
act: the sound is grand, the meaning is a shove. It is funny, strange,
and impossible to forget once you have seen it standing alone.
"""

import os

WORD = "Defenestration"


def main() -> None:
    # Validate the entry contract before writing: exactly one word,
    # 1-280 UTF-8 characters, not blank, no spaces, no punctuation.
    assert WORD.strip(), "word must not be blank"
    assert WORD.strip() == WORD, "word must have no surrounding whitespace"
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    assert WORD.isalpha(), "entry must be a single alphabetic word"
    assert 1 <= len(WORD) <= 280, "word must be 1-280 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)  # no trailing newline


if __name__ == "__main__":
    main()
