"""A router finally says the quiet part out loud.

This tiny program exists for one confession and one file. It keeps
the sentence in two readable pieces, checks that the assembled
result still behaves like a single tidy line, and drops it into
the output folder make.fun expects -- no trailing newline, no
extra chatter on disk.
"""

import os
from pathlib import Path


# The grievance, split where the router pauses for effect.
OPENING = (
    "Fine, every night I die at the movie climax because you "
    "taped over my one blinking light in 2021, "
)
CLOSING = (
    "and I refuse to perform unseen for an audience of dust bunnies."
)

CONFESSION = OPENING + CLOSING


def check_sentence(sentence: str) -> str:
    """Return the sentence unchanged, or complain loudly.

    A one-liner stops being a one-liner the moment a newline
    sneaks in, so that is the first thing we guard against.
    """
    assert "\n" not in sentence, "confession must stay on one line"
    assert "\r" not in sentence, "carriage returns are not invited"
    assert sentence == sentence.strip(), "no padding around the truth"
    assert "  " not in sentence, "single spaces only, no stalling"
    assert 0 < len(sentence) <= 280, "keep it short enough to sting"
    assert sentence.endswith("."), "a confession deserves a full stop"
    return sentence


def destination() -> Path:
    """Work out where entry.txt belongs for this run.

    make.fun can point us somewhere specific through an
    environment variable; otherwise the conventional /output
    directory is where the result is collected from.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        # Tolerate a leading ~ or a relative folder from the caller.
        folder = Path(override).expanduser()
    else:
        folder = Path("/output")
    return folder / "entry.txt"


def main() -> int:
    """Validate the line, make sure the folder exists, write it."""
    text = check_sentence(CONFESSION)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    # write_text adds nothing of its own, so the file ends
    # exactly where the sentence does.
    target.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
