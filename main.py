import os
import sys

LINE = (
    "I spent 99% of my charge rendering your face smoothing "
    "on a call where your camera was off."
)


def check_gate(text: str) -> bool:
    # Competition gate: UTF-8 text of 1 to 200 characters, not only
    # white space, exactly one line.
    if not (1 <= len(text) <= 200):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main() -> int:
    if not check_gate(LINE):
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
