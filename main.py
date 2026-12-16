"""One calm 3 A.M. outage status line, written to /output/entry.txt."""

import os

LINE = (
    "3:07 a.m.: production is down, your data is safe, and Maya "
    "has the pager and a grudge against server 12. "
    "Rollback under way; update in 15."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
