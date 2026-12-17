"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one bug-report subject line to /output/entry.txt. The reporter
in the line is unmistakably the cause of the bug they are reporting.
"""

import os

# One breath, one twist: the proof of innocence is the leak itself.
LINE = (
    "Bug: my screenshot just shared my password with the whole team - "
    "I took it to prove I'd never shared my password."
)


def output_path():
    """Return where the entry text belongs in this environment."""
    folder = "/output" if os.path.isdir("/output") else "."
    return os.path.join(folder, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} characters, limit is 200")
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(path)
    print(LINE)


if __name__ == "__main__":
    main()
