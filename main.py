"""Write the morning-lie entry to /output/entry.txt with a local fallback."""
from pathlib import Path

ENTRY_TEXT = "I’ll rest my eyes till the second alarm—I’m basically up."


def main() -> None:
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().with_name("entry.txt")
        target.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
