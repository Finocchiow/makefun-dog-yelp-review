"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry.

Writes one dog's Yelp-style review line (at most 199 characters, single
line, no trailing newline) to entry.txt. Output directory, in order:
the MAKEFUN_OUTPUT_DIR environment variable when set, /output when
that directory exists, otherwise a local output/ folder.
"""

import os

LINE = "3 stars. The vacuum is a war criminal, the bath is a betrayal, but the toast crusts he drops 'by accident' every morning? Five stars for those alone."


def resolve_output_dir():
    """Return the directory entry.txt should be written to."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main():
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
