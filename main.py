"""One Line, One Whole Story — entry for make.fun.

Writes a single one-line tiny story to /output/entry.txt.

The story, in one sentence: Mara has set two plates every night for forty
years; tonight she sets one, eats slowly, and finally admits the empty chair
— not her husband — is what has been keeping her company. The turn is the
move from two plates to one; the ending reframes the whole forty-year ritual.
"""

LINE = (
    "Every night for forty years, Mara set two plates; tonight she set one, "
    "ate slowly, and finally admitted the empty chair had been keeping her "
    "company, not him."
)

# Gate from the competition rules: /output/entry.txt must be UTF-8 text of
# 1 to 240 characters, not only white space. Refuse to emit anything else.
MIN_CHARS = 1
MAX_CHARS = 240


def main() -> None:
    import os

    text = LINE.strip()
    assert text, "entry must not be only white space"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
