"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit message to /output/entry.txt: the line an AI agent
leaves after a refactor nobody asked for, at 3 a.m.
"""

import os

# One sentence, cheerfully overconfident, typed at 3 a.m. for nobody in
# particular: the refactor nobody asked for, already done.
ENTRY = (
    "refactor(3am): renamed every function to what it actually does, "
    "deleted the one nobody could explain, and the codebase finally "
    "makes sense to me now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
