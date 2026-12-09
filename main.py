"""Deterministic one-liner entry writer.

This program is deterministic: it writes exactly one fixed sentence to
entry.txt and nothing else. It takes no input, makes no network calls,
and always produces the same output. The sentence is a single line of
plain text, within the competition's 1-180 character limit.
"""

import os
import stat

LINE = "Crack an egg into the last minute of the boil, swirl in a spoon of chili crisp and a squeeze of lime — silky yolk, smoky heat, and a broth that tastes like it simmered all day."

assert 1 <= len(LINE) <= 180


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
