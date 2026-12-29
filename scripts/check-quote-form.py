#!/usr/bin/env python3
"""Fail if the quote form can show success without response.ok, or if a 555 number remains."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
INDEX = (ROOT / "index.html").read_text(encoding="utf-8")


def main() -> int:
    problems = []
    if re.search(r"555", INDEX):
        problems.append("index.html still contains a 555 phone number")
    if "tel:" in INDEX:
        problems.append("index.html still contains a tel: link")
    if "response.ok" not in INDEX and "res.ok" not in INDEX:
        problems.append("lead form does not check whether the submit response succeeded")
    if 'id="form-error"' not in INDEX:
        problems.append("lead form has no error message")
    if problems:
        print("Quote form check failed:")
        for item in problems:
            print(f"  - {item}")
        return 1
    print("Quote form check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
