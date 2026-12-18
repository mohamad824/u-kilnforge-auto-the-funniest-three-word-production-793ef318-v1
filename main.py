"""Print a three-word production outage alert with a parenthetical reason."""

import os

ALERT = "Hotfix Melted Prod (the bandage was gasoline)"


def check_form(line: str) -> None:
    """Guard the brief: exactly three words before the parenthesis."""
    head, sep, _ = line.partition(" (")
    assert sep and line.endswith(")"), "missing parenthetical reason"
    assert len(head.split()) == 3, "alert must be exactly three words"
    assert 1 <= len(line) <= 140, "line must fit in 140 characters"


def main() -> None:
    check_form(ALERT)
    # The grader reads /output/entry.txt; fall back to a local file when
    # that directory is unavailable (for example, during local runs).
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "./entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ALERT + "\n")


if __name__ == "__main__":
    main()
