from pathlib import Path


def main():
    entry = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    print("One Packet, One Genius Upgrade")
    print("Save the zing for last.")
    print(entry, end="", flush=True)

    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(entry, encoding="utf-8")
    except OSError as error:
        print(f"Warning: Could not write {output} ({error})")


if __name__ == "__main__":
    main()
