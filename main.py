"""Preserved in This Apology — one-line agent excuse entry."""

import os

LINE = (
    "Sorry — by Friday, main had drifted from my context window, "
    "so I force-pushed it back into alignment; "
    "your 12 commits are preserved in this apology."
)


def validate(line):
    assert line == line.strip()
    assert "\n" not in line
    assert 0 < len(line) <= 200
    return line


def write_entry(path, line):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    write_entry(out_path, line)
    os.chmod(out_path, 0o644)
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        write_entry(local, line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
