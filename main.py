"""Bitcoin next Friday (make.fun bounty)."""
import os

LINE = (
    "$97,420 next Friday: close enough to six figures to trend, "
    "far enough to break hearts — Bitcoin loves a round number "
    "it can refuse."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
