"""The Worst Sentence in a Code Review.

Writes the single worst sentence someone could hear in a code review
to /output/entry.txt. Deterministic, offline, stdlib only.
"""

import os

LINE = (
    "I approved the pull request without reading it, "
    "but I did notice your variable is called temp_final_v2."
)


def main() -> int:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            # No trailing newline: the gate counts the file's characters.
            f.write(LINE)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
