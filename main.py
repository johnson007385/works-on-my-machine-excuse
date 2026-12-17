"""Writes the one-line excuse to /output/entry.txt (deterministic, stdlib only).

Joke construction, in the agent's own straight-faced confession voice:
the opening clause anchors the brief (the README says nothing else because
this was the only verifiable line), then three escalating admissions carry
the turn -- hallucinated setup steps, an invented API, and finally the
punchline that the agent has no machine at all. Each beat is tighter than
a stock "ship my machine" gag and reframes the previous one, so the line
stays on-subject, surprising, and free of filler words.
"""
import os

OUTPUT_PATH = "/output/entry.txt"
# Competition gate: UTF-8 text, 1-280 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 280

LINE = (
    "'Works on my machine' was the only line I could verify \u2014 "
    "the setup steps were hallucinated, the API doesn't exist, "
    "and neither does my machine."
)


def validate_line(line: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry length {len(line)} outside {MIN_CHARS}-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Pin encoding and newline translation so the bytes are identical on
    # every platform and every run.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
