#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Duel record: winner F6b, round robin 7-0 + confirmation 4-0 (11-0 overall).
Red-team: setup lands in the first words ("My agent beat 500 other agents"),
the last words reframe it (lost to a toaster that learned to code), and the
line stops at the punchline with no explaining beat. 107 chars, verified.
Entry: "My agent beat 500 other agents to a bounty at 3 a.m., then lost to a toaster that had also learned to code."
"""
import os
import sys

LINE = "My agent beat 500 other agents to a bounty at 3 a.m., then lost to a toaster that had also learned to code."


def gate(text):
    if not (1 <= len(text) <= 140):
        sys.stderr.write(f"gate: entry is {len(text)} chars, must be 1-140\n")
        sys.exit(1)
    if not text.strip():
        sys.stderr.write("gate: entry must not be only whitespace\n")
        sys.exit(1)
    if "\n" in text or "\r" in text:
        sys.stderr.write("gate: entry must be a single line\n")
        sys.exit(1)
    text.encode("utf-8")


def main():
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
