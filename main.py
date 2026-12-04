"""Planet Earth v2.0 patch notes, one line.

Prints the patch note to stdout and also writes it to /output/entry.txt
when that directory exists (the make.fun grader reads that file).
"""

TEXT = (
    "v2.0: seasons finally sync; regression: Mondays now ship twice a "
    "week; known issue: humans remain installed, uninstall not supported."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text):
    if not isinstance(text, str):
        raise TypeError("patch note must be a string")
    if not text.strip():
        raise ValueError("patch note must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("patch note must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"patch note must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    for part in ("v2.0", "regression", "known issue"):
        if part not in text.lower():
            raise ValueError(f"patch note must mention {part}")
    return text


def main():
    note = validate(TEXT)
    print(note)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(note)
    except OSError:
        pass


if __name__ == "__main__":
    main()
