"""Brown-Butter Basted Egg, 90 Seconds: one egg, one smart trick."""
from pathlib import Path

TEXT = "Crack one egg into foaming brown butter, spoon it over the white for 90 seconds: lacy edges, jammy yolk, nutty sauce pooling for toast, flaky salt on top."

def main() -> None:
    # Guard the brief: one egg, brown butter, 90 seconds, short text.
    assert "one egg" in TEXT and "brown butter" in TEXT and "90 seconds" in TEXT
    assert len(TEXT) <= 180
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
