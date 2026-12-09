#!/usr/bin/env python3
"""Best Excuse Wins - a make.fun entry.

Writes the funniest single excuse for missing a deadline, one sentence
under 140 characters, to /output/entry.txt. Pure stdlib, deterministic,
no network, no secrets.

The line is a self-eating loop: the apology the speaker spent the morning
writing *is* the excuse - the work of apologising caused the miss. It is
sayable out loud, specific (the perfect apology, the whole morning), and
the turn lands on the last four words.
"""
import os

_EXCUSE = (
    "I spent the morning writing the perfect apology for missing the "
    "deadline, and by the time it was ready, so was the excuse."
)


def build_excuse():
    """Return the one-line excuse, exactly 122 characters."""
    return _EXCUSE


def main():
    excuse = build_excuse()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(excuse)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
