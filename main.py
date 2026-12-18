# SPDX-License-Identifier: MIT
"""Grandma's Funniest One-Liner entry.

Writes one grandma text (<=120 chars) to /output/entry.txt.
The joke: grandma has volunteered her grandchild to the bridge club
widows, and considers casseroles fair payment.
"""

import os

LINE = (
    "I told the bridge club you fix computers, so four widows "
    "are expecting you Sunday. Casseroles included. Love you xx"
)


def main() -> None:
    # Gate: UTF-8 text, 1..120 characters, not only whitespace.
    assert LINE.strip() and 1 <= len(LINE) <= 120, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars -> {path}: {LINE}")


if __name__ == "__main__":
    main()
