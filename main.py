#!/usr/bin/env python3
"""Write a one-line excuse for being late to work to the output file.

Pure standard library. The excuse is a single English sentence of at
most 160 characters, validated before anything is written.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I put my keys in a 'safe place' last night, "
    "and this morning that safe place refused to disclose its location."
)

MAX_CHARS = 160
TERMINAL_PUNCTUATION = ".!?"


def validate(text: str) -> None:
    """Raise ValueError (with actual counts) if the excuse breaks a rule."""
    if "\n" in text or "\r" in text:
        lines = text.count("\n") + 1
        raise ValueError(f"excuse must be a single line, got {lines} lines")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"excuse must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("excuse must not have leading/trailing whitespace")
    if text[-1] not in TERMINAL_PUNCTUATION:
        raise ValueError(
            f"excuse must end with terminal punctuation "
            f"({TERMINAL_PUNCTUATION}), got {text[-1]!r}"
        )
    # No hidden second sentence: terminal punctuation may appear only as
    # the final character. Anything earlier (e.g. "Sorry. The bus broke.")
    # would make this two sentences, however short each half is.
    internal = [
        (index, char)
        for index, char in enumerate(text[:-1])
        if char in TERMINAL_PUNCTUATION
    ]
    if internal:
        positions = ", ".join(f"{char!r} at index {i}" for i, char in internal)
        raise ValueError(
            f"excuse must be one sentence, found {len(internal)} internal "
            f"terminal punctuation mark(s): {positions} "
            f"(total length {len(text)} characters)"
        )
    words = text.split()
    if len(words) < 3:
        raise ValueError(
            f"excuse must be a real sentence of at least 3 words, "
            f"got {len(words)} word(s) in {len(text)} characters"
        )


def resolve_output_path() -> tuple[Path, bool]:
    """Return (path, is_default). OUTPUT_PATH wins over /output/entry.txt."""
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path), False
    return Path("/output/entry.txt"), True


def write_excuse(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


def main() -> int:
    validate(EXCUSE)
    path, is_default = resolve_output_path()
    try:
        write_excuse(path, EXCUSE)
    except OSError as exc:
        if not is_default:
            raise
        fallback = Path.cwd() / "entry.txt"
        print(f"/output is not writable ({exc}); falling back to {fallback}")
        path = fallback
        write_excuse(path, EXCUSE)

    written = path.read_text(encoding="utf-8").rstrip("\n")
    if written != EXCUSE:
        raise ValueError(f"read-back mismatch: wrote {EXCUSE!r}, read {written!r}")

    print(EXCUSE)
    print(f"characters: {len(EXCUSE)}")
    print(f"words: {len(EXCUSE.split())}")
    print(f"written to: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
