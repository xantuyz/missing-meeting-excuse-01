import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry, I rehearsed my update in the shower so well "
    "my brain marked the meeting attended."
)


def output_dir():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check(line):
    words = line.split()
    assert line.strip(), "excuse must not be blank"
    assert len(line) <= 150, "excuse exceeds the 150-character gate"
    assert len(words) <= 20, "excuse exceeds the 20-word limit"
    assert line.endswith("."), "excuse must end as one sentence"
    assert line.count(".") == 1, "excuse must be a single sentence"
    assert "\n" not in line, "excuse must stay on one line"


def main():
    check(EXCUSE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(EXCUSE + "\n", encoding="utf-8")
    written = entry.read_text(encoding="utf-8").rstrip("\n")
    assert written == EXCUSE, "read-back does not match the excuse"
    check(written)


if __name__ == "__main__":
    main()
