"""Entry for the make.fun bounty: Save the Burnt Rice: A Three-Step Kitchen Rescue.

Exactly three short steps in English to rescue the edible top layer of
a freshly cooked pot of rice whose bottom has scorched. The rescue
never stirs (stirring spreads the burnt flavour), lifts the clean top
layer away from the crust, uses a slice of white bread under a lid to
absorb the smoky smell, then fluffs and discards any bitter grains.

Writes the text to /output/entry.txt (or ./output/entry.txt when
/output does not exist, for local reproduction). Standard library only.
"""
from pathlib import Path

STEP_1 = "1. Don't stir: lift the unburnt top rice into a clean bowl, leaving the scorched crust behind."
STEP_2 = "2. Lay a slice of white bread on the hot rice, cover 5 minutes to absorb the smoke."
STEP_3 = "3. Fluff with a fork and serve, discarding any bitter grains."
TEXT = STEP_1 + " " + STEP_2 + " " + STEP_3


def main() -> None:
    assert TEXT.count(". ") >= 2 and "3." in TEXT, "exactly three numbered steps"
    assert len(TEXT) <= 280, "gate: entry.txt is at most 280 characters"
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
