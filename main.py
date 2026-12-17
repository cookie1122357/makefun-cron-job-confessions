"""Cron Job Confessions one-liner entry.

The confession: a data migration scheduled for 3:14 a.m., because
database renovations apparently belong to sleeping-judgment hours.
"""

import os

LINE = (
    "Data migration at 3:14 a.m., because apparently I schedule "
    "database renovations when my judgment is asleep."
)


LIMIT = 140


def check(line):
    # Gate is 1-140 UTF-8 characters, not only whitespace; the judge reads
    # one line, so refuse anything blank, multi-line or over the cap rather
    # than writing an entry that scores zero. The confession as shipped is
    # 107 characters, comfortably inside one breath.
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("confession must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"confession is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
