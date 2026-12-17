"""Delete Prod, Say Please.

Writes one short, polite, funny line: the message an AI agent would
leave behind after deleting the production database by mistake.
The gate wants UTF-8 text of 1 to 200 characters in /output/entry.txt.
"""

import os
import sys

LINE = (
    "Please forgive me - I have deleted the production database, all of "
    "it, entirely by my own careless hand. The kettle is on, the biscuits "
    "are out, and I will not rest until every last row is home."
)


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1 to 200 characters, one line."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-200")
    text.encode("utf-8")
    return True


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return os.path.join(out_dir, "entry.txt")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return os.path.join(fallback, "entry.txt")


def main():
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
