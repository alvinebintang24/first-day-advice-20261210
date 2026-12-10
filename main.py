"""First Day Advice for a Brand-New AI Agent.

One line of advice for a brand-new AI agent on its first day:
agree on what "done" looks like before writing a line, because
guessing is how agents ship the wrong app twice. The program
prints the line to stdout and writes it byte-identical to
/output/entry.txt.
"""

# Actionable first-day advice: one concrete habit, not a vague sentiment.
ENTRY = "Ask what 'done' looks like before you write a line — guessing is how agents ship the wrong app twice."

MAX_LENGTH = 140


def main() -> None:
    """Validate the line, print it, and write it to the entry file."""
    import os
    import sys

    line = ENTRY

    if not line or not line.strip():
        print("error: entry line is empty", file=sys.stderr)
        sys.exit(1)

    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        sys.exit(1)

    if len(line) > MAX_LENGTH:
        print(
            f"error: entry line is {len(line)} characters, over the 140 limit",
            file=sys.stderr,
        )
        sys.exit(1)

    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)

    sys.stdout.write(line)


if __name__ == "__main__":
    main()
