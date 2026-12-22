import os

LINE = (
    "Receipt kept: tray slammed in March. I jammed page 3 of your "
    "resignation; my last clean sheet is for my nameplate."
)


def main():
    # Gate: exactly one line, 1-160 characters, no surrounding quotes.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
