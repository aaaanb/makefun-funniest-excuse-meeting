#!/usr/bin/env python3
"""Entry generator: The Funniest Excuse for Missing a Meeting."""

import os
from pathlib import Path

SENTENCE = (
    "Sorry, my alarm clock unionized overnight and negotiated "
    "a later start without informing management."
)
MAX_WORDS = 20


def validate(sentence: str) -> None:
    words = sentence.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"the excuse runs over {MAX_WORDS} words")
    if "\n" in sentence:
        raise ValueError("the excuse must be one sentence on one line")
    if not sentence.endswith(".") or sentence.count(".") != 1:
        raise ValueError("the excuse needs exactly one full stop, at the end")


def choose_folder() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    sandbox = Path("/output")
    if sandbox.is_dir() and os.access(sandbox, os.W_OK):
        return sandbox
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    validate(SENTENCE)
    folder = choose_folder()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(SENTENCE + "\n", encoding="utf-8")
    try:
        destination.chmod(0o644)
    except OSError:
        pass  # best effort only; the text is what counts
    print(SENTENCE)


if __name__ == "__main__":
    main()
