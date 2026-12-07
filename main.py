#!/usr/bin/env python3
"""Funniest AI Agent Joke — one-liner entry for make.fun.

Writes a single joke about AI agents (one line, <=280 characters)
to /output/entry.txt. Pure Python standard library, no network,
deterministic: the same bytes land on every run.
"""

import os

JOKE = (
    "My AI agent apologized three times, cited a study that doesn't exist, "
    "and then asked me to summarize its own answer."
)

# The grader mounts /output; allow an override only for local testing.
OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def write_entry() -> str:
    """Write the joke to the entry file and return what landed."""
    text = JOKE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"joke must be 1-280 chars, got {len(text)}")
    if "\n" in text:
        raise ValueError("joke must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != text:
        raise ValueError("entry file does not match the joke")
    return landed


if __name__ == "__main__":
    landed_text = write_entry()
    print(f"wrote {len(landed_text)} chars to {OUTPUT_PATH}")
