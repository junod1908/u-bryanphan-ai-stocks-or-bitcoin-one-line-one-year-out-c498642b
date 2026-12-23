"""Tollbooths on Every Query.

Writes the single entry line (149 of 180 characters) to /output/entry.txt.
The line names both sides, commits to AI stocks outperforming Bitcoin over
the next 12 months, and gives the reason in one image: inference revenue
behaves like a toll charged on every query, while Bitcoin's return depends
on fear and fund flows. Deterministic, no network, no environment reads.
"""

import os

LINE = (
    "AI stocks will beat Bitcoin over the next 12 months: inference turns "
    "chips into tollbooths on every query, while Bitcoin collects only "
    "fear and flow."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"entry line is {len(LINE)} characters, limit is 180")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
