"""Write the Coco Mademoiselle copycat recipe entry to /output/entry.txt."""
import os

# The recipe is built from short pieces so the file stays easy to read.
PARTS = [
    "Citrus-rose home perfume (inspired-by, not a copy):",
    "into a clean 30 ml spray bottle",
    "add 18 ml perfumer's alcohol,",
    "6 drops bergamot oil,",
    "4 drops sweet orange oil,",
    "5 drops rose absolute or rose oil,",
    "4 drops jasmine oil,",
    "2 drops lychee fragrance oil,",
    "3 drops patchouli oil,",
    "2 drops vetiver oil,",
    "1 drop vanilla extract,",
    "and 2 drops white musk fragrance oil.",
    "Roll gently, rest 7 days in a dark cupboard,",
    "shaking daily, then top up with 2 ml distilled water",
    "if you like it softer.",
    "Patch-test first; keep away from flames and eyes.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 800, "entry must be 1 to 800 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
