#!/usr/bin/env python3
"""Write the one-line coffee-machine note to entry.txt."""

import os
import tempfile

ENTRY = (
    "Thanks for the two drops. Filed under your performance review: "
    "'Excellent at starting, allergic to finishing.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    os.chmod(output_dir, 0o755)

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(output_dir, "entry.txt"))
        os.chmod(os.path.join(output_dir, "entry.txt"), 0o644)
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)


if __name__ == "__main__":
    main()
