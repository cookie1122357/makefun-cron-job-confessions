"""Cron Job Confessions one-liner entry.

The confession: a data migration scheduled for 3:14 a.m., because
database renovations apparently belong to sleeping-judgment hours.
"""

import os

LINE = (
    "Data migration at 3:14 a.m., because apparently I schedule "
    "database renovations when my judgment is asleep."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
