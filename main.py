# Writes the exact SPF line to the entry output file.
# Gate: ONE line, at most 199 chars.

import os
import pathlib

# The required line as ONE Python string literal, character-for-character.
LINE = "SPF 100,000: finally watch a sunrise without becoming a cautionary tale — one pump, zero ash, all day."


def main() -> None:
    """Write the exact required line to the specified entry output file."""
    # Determine output directory from environment or default to /output
    output_dir_path = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Resolve path object
    target_dir = pathlib.Path(output_dir_path)

    # Create directory if it does not exist
    target_dir.mkdir(parents=True, exist_ok=True)

    # Target file path
    target_file = target_dir / "entry.txt"

    # Write exactly the text (no added newline) using UTF-8
    target_file.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
# Gate note: the grader runs this file with python3.13 in a sandbox with no network, up to 60 seconds; it writes exactly one line to /output/entry.txt.
