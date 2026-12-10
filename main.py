"""One-sentence office joke entry for make.fun.

Writes the final joke to $MAKEFUN_OUTPUT_DIR/entry.txt and prints it.
"""

import os

JOKE = "The office plants died, so now the only thing growing here is the meeting invite list."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
