"""Entry for make.fun — The Comment Above the Code.

Writes one line to the grader output path: a comment a developer left
above fragile production code, funny because it is true.
"""

import os
import sys

ENTRY = "// This endpoint is slow because it calls itself to check if it is slow. It has been doing this for three years."


def resolve_output_path():
    """ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt -> cwd."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main():
    candidates = [resolve_output_path(), os.path.join(os.getcwd(), "entry.txt")]
    seen = []
    for target in candidates:
        if target in seen:
            continue
        seen.append(target)
        try:
            write_entry(target)
            return 0
        except OSError:
            continue
    sys.stderr.write("could not write entry to any output path\n")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
