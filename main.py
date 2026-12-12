"""Loading screen tip for real life: one fake-helpful sentence, stdlib only."""
import os

LINE = "Tip: you cannot skip this cutscene; holding the button only unlocks the achievement 'Attended Another Meeting'."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
