#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent.

Emits the advice line to stdout with no trailing newline and writes the
identical bytes to the entry file, so both outputs always agree.
"""
import os
import sys

ADVICE = "Ask what 'done' looks like before you write a line — guessing is how agents ship the wrong app twice."
LIMIT = 140


def check_single_line(text):
    if "\n" in text or "\r" in text:
        raise ValueError("advice must be exactly one line")
    if len(text) > LIMIT:
        raise ValueError("advice is longer than 140 characters")


def entry_bytes():
    check_single_line(ADVICE)
    return ADVICE.encode("utf-8")


def destination():
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    payload = entry_bytes()
    sys.stdout.buffer.write(payload)
    sys.stdout.buffer.flush()
    target = destination()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
