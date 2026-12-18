"""Write the entry for this make.fun bounty to /output/entry.txt."""

import os

ENTRY = 'Sorry boss, I set five alarms and apparently formed a union with all of them; woke up two hours late, sprinting in now.'
MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY == ENTRY.strip(), "entry must not carry padding"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
