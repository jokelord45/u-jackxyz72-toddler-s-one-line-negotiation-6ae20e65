"""Toddler's One-Line Negotiation entry.

Revision 2: draft 1's sleepy-eyes / awake-ears split was cute but a
familiar gag, and the bargaining was soft. That version traded it for
a specific bedtime ritual a toddler would genuinely litigate: the
page turned before the pointing-at-the-dog part, so by toddler law
the story did not count and must be read again.

Revision 3 (final): tightened from 113 characters -- "that one" and
"gotta" sound more like a toddler actually talking than "that story"
and "have to", and the shorter run-on keeps the grievance, the
counting logic, and the demand landing in one breath.
"""

import os

LINE = (
    "Mama, that one didn't count, you turned the page before "
    "I pointed at the dog, so we gotta read it again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
