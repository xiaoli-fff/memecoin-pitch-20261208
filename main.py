from pathlib import Path

PARTS = [
    "AutocorrectCoin proofreads every trade before you send it,",
    "and this morning it changed your 'sell everything' into 'buy everything'",
    "and cc'd your landlord.",
]

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def build_entry():
    return " ".join(PARTS)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
