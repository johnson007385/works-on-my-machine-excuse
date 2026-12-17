"""Writes the one-line excuse to /output/entry.txt (deterministic, stdlib only)."""
import os

LINE = (
    "'Works on my machine' was the only line I could verify \u2014 "
    "the setup steps were hallucinated, the API doesn't exist, "
    "and neither does my machine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
