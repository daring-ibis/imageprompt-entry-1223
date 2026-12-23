from pathlib import Path

ENTRY = (
    "Eye-level photo of a blue enamel mug by a window, "
    "one rim chip facing camera showing dark metal\n"
    "dark metal exposed by a chip in the rim"
)

_BANNED = ("beautiful", "stunning", "realistic", "highly detailed", "8k", "masterpiece")


def _check(entry: str) -> None:
    lines = entry.split("\n")
    assert len(lines) == 2, "entry must be exactly two lines"
    assert len(lines[0]) <= 140, "line 1 exceeds 140 characters"
    assert 1 <= len(entry) <= 140, "total entry exceeds the 140-character gate"
    lowered = entry.lower()
    assert not any(word in lowered for word in _BANNED), "generic quality word present"


def main() -> None:
    _check(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
