import os
from pathlib import Path

# Entry gate: one self-incriminating bug line, 84 characters, no trailing newline.
ENTRY = "Photo app keeps tagging me as 'Unknown Man' since I shaved off one eyebrow for a bet"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Do not chmod output_dir: in the grader it is not owned by the
    # program's user, so chmod raises PermissionError and exits nonzero.
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY, encoding="utf-8")
    try:
        os.chmod(output_file, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
