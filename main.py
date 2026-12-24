"""Badge rejected, loyalty interrogated, meetings indicted."""

import os

OPENING = "Sorry I'm late — my badge wouldn't scan, "
MIDDLE = "so security made me prove I work here "
PROOF = "by naming 3 meetings that should've been emails"
ENDING = " — I passed."
LINE = OPENING + MIDDLE + PROOF + ENDING


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
