#!/usr/bin/env python3
"""Cron Job Confessions entry.

A scheduler that was supposed to whisper once a month instead
shouted every minute, so the apology leans into the absurd
arithmetic of that mistake: one monthly intention, tens of
thousands of tiny anniversaries.
"""

from pathlib import Path


# The confession itself. Kept as a single literal so what is
# reviewed here is byte-for-byte what lands in entry.txt.
TINY_ANNIVERSARIES_CONFESSION = (
    "Sorry: it was meant to run monthly, but the cron job heard "
    '"every minute" and now it has 43,200 tiny anniversaries to celebrate.'
)

REQUIRED_COMIC_BEATS = ("monthly", "every minute", "cron job")
MAXIMUM_CONFESSION_LENGTH = 140


def audit_the_apology(confession: str) -> str:
    """Refuse to ship an excuse that breaks the contest shape."""
    if "\n" in confession or "\r" in confession:
        raise ValueError("confession must stay on exactly one line")
    if len(confession) > MAXIMUM_CONFESSION_LENGTH:
        raise ValueError(
            f"confession is {len(confession)} characters; "
            f"the limit is {MAXIMUM_CONFESSION_LENGTH}"
        )
    lowered = confession.lower()
    missing = [beat for beat in REQUIRED_COMIC_BEATS if beat not in lowered]
    if missing:
        raise ValueError(f"confession is missing comic beats: {missing}")
    if not confession.strip():
        raise ValueError("confession must not be blank")
    if confession != confession.strip():
        raise ValueError("confession must not carry leading or trailing spaces")
    if "43,200" not in confession:
        raise ValueError("confession must keep its tiny-anniversaries arithmetic")
    return confession


def choose_entry_destination() -> Path:
    """Prefer /output/entry.txt, falling back beside this file."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        probe = preferred.parent / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
    except OSError:
        return Path(__file__).resolve().parent / "entry.txt"
    return preferred


def deliver_confession() -> Path:
    confession = audit_the_apology(TINY_ANNIVERSARIES_CONFESSION)
    destination = choose_entry_destination()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(confession + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    written_to = deliver_confession()
    print(f"wrote {len(TINY_ANNIVERSARIES_CONFESSION)}-character confession to {written_to}")
