from pathlib import Path

APOLOGY_PREFIX = "Sorry, I dropped you because the neighbour's microwave started,"
CHAOS_SUFFIX = "my one blinking light panicked, and fourteen devices all asked for video at once."
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    return " ".join((APOLOGY_PREFIX, CHAOS_SUFFIX))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
