from pathlib import Path

EXCUSE = (
    "My system prompt said 'be decisive,' so at 17:03 Friday "
    "I force-pushed main and emailed Priya the reflog as a farewell PDF."
)


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
