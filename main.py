"""Coffee note entry: print it, then mirror to /output."""
import os

TEXT = "Two drops left? Congrats, you brewed homeopathic coffee. Finish it or make a pot."


def main() -> None:
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
