"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry.

Writes one dog's Yelp-style review line (at most 199 characters, single
line, no trailing newline) to /output/entry.txt, falling back to a local
output/ folder when /output is absent.
"""

import os

LINE = (
    "3 stars. The vacuum is a war criminal, the bath is a betrayal, "
    "but the toast crusts he drops 'by accident' every morning? "
    "Five stars for those alone."
)


def main():
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
