"""make.fun bounty entry for resolution-i-already-broke."""

import os


ENTRY = "My resolution was no sugar, but the bakery gave me a free sample at 9 AM and I considered that legally a rescue."

assert len(ENTRY) <= 160


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
            output.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output:
            output.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
