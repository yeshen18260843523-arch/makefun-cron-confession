"""A scheduler apology: monthly intent, minute-by-minute enthusiasm."""

from pathlib import Path

MISHEARD_SCHEDULE = (
    "Sorry — I set it to monthly, but the cron job heard 'every minute' "
    "and has been enthusiastically keeping that promise."
)
CONFESSION_LIMIT = 140


def verify_confession(apology: str) -> dict:
    checks = {
        "single_line": "\n" not in apology,
        "within_limit": len(apology) <= CONFESSION_LIMIT,
        "names_intent": "monthly" in apology,
        "names_mistake": "every minute" in apology,
        "mentions_cron": "cron job" in apology,
        "opens_with_apology": apology.startswith("Sorry —"),
        "intent_before_mistake": apology.index("monthly") < apology.index("every minute"),
    }
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise ValueError(f"confession failed checks: {', '.join(failed)}")
    return checks


def file_confession() -> Path:
    verify_confession(MISHEARD_SCHEDULE)
    spool = Path("/output")
    try:
        spool.mkdir(parents=True, exist_ok=True)
        record = spool / "entry.txt"
        record.write_text(MISHEARD_SCHEDULE + "\n", encoding="utf-8")
    except OSError:
        record = Path(__file__).resolve().parent / "entry.txt"
        record.write_text(MISHEARD_SCHEDULE + "\n", encoding="utf-8")
    print(MISHEARD_SCHEDULE)
    print(f"characters: {len(MISHEARD_SCHEDULE)}")
    return record


if __name__ == "__main__":
    file_confession()
