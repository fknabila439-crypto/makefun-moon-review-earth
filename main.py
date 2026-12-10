"""One Line: The Moon's Review of Earth — make.fun entry program.

Reads the entry line from LINE.txt (same directory) and writes it,
exactly once, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, standard library only, no network, no clock, no randomness.
The gate checks /output/entry.txt is UTF-8 text of 1 to 140 characters.
The line here is 113 characters. The program validates the line itself
(single line, 1-140 characters) before writing, so a bad line fails loudly
instead of producing an entry the gate would reject. The line is the Moon's
star review of Earth: concrete about the tides it pulls and the neighbours
who now stare back, with the sting landing on the missing thank-you.
"""

import os

LINE_FILE = "LINE.txt"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, LINE_FILE), "r", encoding="utf-8") as f:
        line = f.read().strip()
    # Gate: exactly one line, 1-140 characters, as the bounty requires.
    # Fail loudly here instead of writing an entry the sealed gate rejects.
    if not line or "\n" in line or len(line) > 140:
        raise ValueError("entry line must be a single line of 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
