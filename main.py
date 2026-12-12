"""The honest restart-required popup, as a single plain-text line."""

import os

LINE = (
    "Restart required — honestly, we waited until you had 40 unsaved tabs "
    "and finally remembered why tab 37 was open. "
    "Snooze is just a button we drew. [Restart now] [Later*]"
)


def main() -> None:
    # Field rule: one plain-text line, at most 199 characters.
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
