"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest 'Restart Required to Install Updates' popup line
to /output/entry.txt (falling back to ./output/entry.txt when /output is
not writable), for the make.fun bounty of the same name.

The joke lands because the popup names exactly what it is about to destroy:
forty unsaved tabs, a render at 97%, and a letter finished at 2:14 a.m.
"""

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs, the render "
    "stuck at 97%, and the letter you finally finished at 2:14 a.m. will not "
    "survive — but don't worry, this update is very important."
)


def build() -> str:
    """Return the entry line, enforcing the 1-199 character gate."""
    line = LINE.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = build()
    try:
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        out_path = "./output/entry.txt"
        import os

        os.makedirs("./output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(f"Wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()
