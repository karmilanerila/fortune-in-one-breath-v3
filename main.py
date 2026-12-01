#!/usr/bin/env python3
"""Fortune in One Breath V3.

Writes one single-sentence fortune for a person living in 2026 to
``entry.txt`` inside the output directory the harness provides.

Angle (structurally different from V2's algorithm-learning line): a
concrete 2026 warning with a generous turn — the ping can wait, the
human next to you cannot. One sentence, no gimmick, no scolding.
"""

import os

FORTUNE = "The notification can wait; the person beside you cannot."


def validate(text):
    """Enforce the bounty gate: 1-80 UTF-8 chars, not only whitespace."""
    encoded = text.encode("utf-8")
    if not 1 <= len(encoded) <= 80:
        raise ValueError("fortune must be 1-80 UTF-8 characters, got %d" % len(encoded))
    if not text.strip():
        raise ValueError("fortune must not be only whitespace")
    if text.count(".") > 1 or "?" in text or "!" in text:
        raise ValueError("fortune must read as a single sentence")
    return text


def resolve_output_dir():
    """Honour MAKEFUN_OUTPUT_DIR; fall back to /output when unset/blank."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured if configured else "/output"


def main():
    fortune = validate(FORTUNE)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = fortune.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
