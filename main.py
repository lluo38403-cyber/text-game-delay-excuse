"""One-line excuse entry: why the game studio is delaying the launch again."""

# The excuse below is a single hand-written sentence.
import os

EXCUSE = "We are delaying launch because our lead designer discovered the final boss fight is just our crunch schedule wearing a dragon costume, and frankly the dragon deserves better."

DEST = "/output"


def main():
    os.makedirs(DEST, exist_ok=True)
    out_path = os.path.join(DEST, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as out:
        out.write(EXCUSE)


if __name__ == "__main__":
    main()
