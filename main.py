"""Wi-Fi Router Confession entry, written deterministically.

Writes the entry to entry.txt inside $MAKEFUN_OUTPUT_DIR when set,
otherwise /output/entry.txt, falling back to ./entry.txt.
Stdlib only, no randomness, no network.
"""

import os
from pathlib import Path

# A deadpan router confession: it dies at a specific nightly minute
# under the household's movie, downloads, and video call, then gets
# blamed by the family it never chose.
ENTRY = (
    "Fine, I confess: I cut out at 11:47 p.m. because you launch "
    "a 4K movie, three downloads, and a video call, then glare at "
    "my blinking light like I chose this family."
)

MAX_CHARS = 280


def candidate_paths():
    """Yield output locations in order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    payload = ENTRY + "\n"
    assert len(payload) <= MAX_CHARS
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
