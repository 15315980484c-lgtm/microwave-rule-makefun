"""Write one ultra-polite office microwave rule to the output file."""

import os

LINE = (
    "Dearest colleagues, please do not microwave fish uncovered: "
    "we're delighted you caught lunch, but we'd rather not smell "
    "the sequel until Friday."
)


def main() -> None:
    assert len(LINE) <= 160 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
