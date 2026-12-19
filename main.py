"""Offline entry for: The Funniest Excuse for Missing a Meeting"""
import os
from pathlib import Path

ENTRY = 'Sorry, my alarm clock unionized overnight and negotiated a later start without informing management.'

assert len(ENTRY.split()) <= 20
assert "\n" not in ENTRY
assert ENTRY.endswith(".") and ENTRY.count(".") == 1

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target = Path(output_dir) / "entry.txt"
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        target = Path("/output/entry.txt")
    else:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    print(ENTRY)

if __name__ == "__main__":
    main()
