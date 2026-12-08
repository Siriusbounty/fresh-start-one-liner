"""Write one line of advice for a fresh start to /output/entry.txt.

One line, one sentence, plain words, actionable tonight.
"""

import os

LINE = "Tonight, put one clean shirt by the door \u2014 tomorrow, you walk out already started."


def main():
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(LINE.encode("utf-8"))
    # Read-back verification: what was written must be exactly LINE.
    with open("/output/entry.txt", "rb") as f:
        assert f.read().decode("utf-8") == LINE, "read-back mismatch"


if __name__ == "__main__":
    main()
