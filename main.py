"""Entry for the make.fun bounty: Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes the judged text to /output/entry.txt (or ./output/entry.txt
when /output does not exist, for local reproduction).
"""
from pathlib import Path

TEXT = "1. Don't stir: lift the unburnt top rice into a clean bowl, leaving the scorched crust behind. 2. Lay a slice of white bread on the hot rice, cover 5 minutes to absorb the smoke. 3. Fluff with a fork and serve, discarding any bitter grains."


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
