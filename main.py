"""One-line excuse entry for "It Works on My Machine".

The whole program does a single job: it takes the excuse below and
saves it as the entry file the bounty harness reads. Nothing is
fetched, executed, or signed; it is just a string going to disk.
"""

from pathlib import Path

# The entry itself: a dev laptop propped up by a forgotten env var,
# exposed the moment QA opened it on the demo call.
EXCUSE = (
    "It worked on my machine because my laptop still had DEBUG_MODE=1 "
    "in a .env from 2023, and it died the second Sarah from QA opened "
    "it at 9am on the demo call."
)

# The bounty caps the excuse at 200 characters; fail loudly if it
# ever grows past that.
MAX_CHARS = 200

# Where the harness looks for the finished entry.
DESTINATION = Path("/output/entry.txt")


def save_entry() -> Path:
    """Write the excuse to the output file and make it world-readable."""
    if len(EXCUSE) > MAX_CHARS or "\n" in EXCUSE:
        raise ValueError("Excuse must be one line of at most 200 characters")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(EXCUSE + "\n", encoding="utf-8")
    DESTINATION.chmod(0o644)
    return DESTINATION


if __name__ == "__main__":
    saved = save_entry()
    print(f"Wrote {len(EXCUSE)} characters to {saved}")
