"""Write the umbrella's excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I did not vanish; I retired to the taxi rank after you "
    "opened me indoors, bent my ribs, and called the storm 'a drizzle.'"
)


def main() -> None:
    if "\n" in LINE:
        raise ValueError("umbrella excuse must be a single line")
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"umbrella excuse length out of range: {len(LINE)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
