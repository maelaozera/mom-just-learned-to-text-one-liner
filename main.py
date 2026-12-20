import os

PARTS = [
    "DON'T TELL YOUR SISTER I SAID HER ",
    "POT ROAST TASTED LIKE A ",
    "WET PHONE BOOK — WAIT, ",
    "WHY AM I IN THE FAMILY GROUP?",
]


def build_line():
    return "".join(PARTS)


def main():
    text = build_line()
    if not text.strip() or not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
