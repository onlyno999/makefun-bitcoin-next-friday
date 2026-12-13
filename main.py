"""One number and one reason for Bitcoin next Friday."""

PREDICTION = "$97,420 next Friday"
REASON = (
    "close enough to six figures to trend, far enough to break hearts — "
    "Bitcoin loves a round number it can refuse."
)


def build_line():
    # Number first, because that is all anyone screenshots.
    return ": ".join([PREDICTION, REASON])


def main():
    import os

    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
