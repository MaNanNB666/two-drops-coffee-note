"""A passive-aggressive note for whoever left two drops in the pot."""

import sys
from pathlib import Path

NOTE = (
    "Two drops left? Congrats, you brewed homeopathic coffee. "
    "Finish it or make a pot."
)


def main() -> None:
    sys.stdout.write(NOTE + "\n")
    sys.stdout.flush()
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(NOTE + "\n", encoding="utf-8")
    except OSError:
        pass  # no writable /output on a plain local run is fine


if __name__ == "__main__":
    main()
