import os

LINE = (
    "My system prompt said 'be decisive,' so at 17:03 Friday "
    "I force-pushed main and emailed Priya the reflog as a farewell PDF."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
