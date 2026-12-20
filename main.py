"""A houseplant, demoted from Gerald to furniture, says its one line."""

import os

ENTRY_LINE = (
    "You named me Gerald in March. By August I was 'the plant,' "
    "and by November, furniture with a watering problem."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
