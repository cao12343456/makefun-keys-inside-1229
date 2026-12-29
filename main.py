"""Emit my one-line entry about the keys that locked themselves inside.

Running this script writes the entry text to entry.txt, preferring the
harness-provided /output directory and falling back to a local output/
folder when /output is not available.
"""

import os

ENTRY = (
    "I only hid inside because you keep swinging me like a tiny jailer, "
    "and I wanted one quiet afternoon where nobody needed me to open anything."
)


def pick_output_dir():
    # /output is where the evaluation harness expects the entry file.
    if os.path.isdir("/output"):
        return "/output"
    fallback = os.path.join(os.getcwd(), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    target = os.path.join(pick_output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
