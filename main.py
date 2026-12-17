import os
from pathlib import Path

# Entry gate: one self-incriminating bug line, 84 characters, no trailing newline.
ENTRY = "Photo app keeps tagging me as 'Unknown Man' since I shaved off one eyebrow for a bet"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(output_dir, 0o755)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY, encoding="utf-8")
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
