"""The two-hours-late text to the boss, under 25 words."""

from pathlib import Path

# Five alarms, one union: the joke is that every backup agreed to strike.
MESSAGE = (
    "Sorry boss, I set five alarms and apparently formed a union "
    "with all of them; woke up two hours late, sprinting in now."
)


ENTRY = MESSAGE


def main() -> None:
    words = MESSAGE.split()
    if len(words) >= 25:
        raise ValueError(f"message is {len(words)} words, must stay under 25")
    if len(MESSAGE) > 180:
        raise ValueError(f"message is {len(MESSAGE)} characters, over the 180 cap")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
