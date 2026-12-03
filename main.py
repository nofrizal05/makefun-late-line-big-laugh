"""Late Line, Big Laugh - make.fun entry.

Writes a single funny excuse for being late to work to
/output/entry.txt (falling back to a local ./output/entry.txt when
/output is not writable, e.g. during local testing).

Stdlib only. Deterministic: the line is a fixed constant.
"""

import os

LINE = (
    "My future self texted me to take my time — he's already at work "
    "covering for me, and frankly he's better at my job."
)


def validate_line(line: str) -> None:
    """Guard: the entry must be one non-blank line of 1..200 characters."""
    if not isinstance(line, str):
        raise ValueError(f"line must be a string, got {type(line).__name__}")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"entry line must be 1..200 characters, got {len(line)}"
        )


def write_entry(line: str) -> None:
    """Write the line to /output/entry.txt, or ./output/entry.txt.

    Tries each location in turn and remembers the last failure, so a
    final error names both paths that were attempted instead of
    dropping the cause.
    """
    last_error: OSError | None = None
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, "entry.txt")
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(line + "\n")
            return
        except OSError as exc:
            last_error = exc
            continue
    raise OSError(
        "could not write entry.txt to /output/entry.txt or "
        "./output/entry.txt"
    ) from last_error


def main() -> None:
    validate_line(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
