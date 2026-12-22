"""Print the contest title and preserve the entry exactly as written."""

from pathlib import Path
import sys

TITLE = "One Packet, One Genius Upgrade"


def main() -> None:
    entry = Path(__file__).with_name("entry.txt").read_bytes()
    print(TITLE, "-" * len(TITLE), sep="\n", flush=True)
    sys.stdout.buffer.write(entry)


if __name__ == "__main__":
    main()
