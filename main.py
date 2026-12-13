import os
from pathlib import Path

ENTRY = (
    "3 a.m., my light on you eating Mum's trifle with a serving spoon, "
    "mumbling 'checking it's set.' At breakfast you'll blame the dog. "
    "He's shut in the laundry."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
