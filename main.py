"""Text From Dad: write one dad text to /output/entry.txt."""

import os

LINE = (
    "I won't tell your mother. "
    "I'll just act weird at dinner until she drags it out of me. - Dad"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
