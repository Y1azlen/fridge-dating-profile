import os

LINE = (
    "I'm his fridge: three hot sauces, zero vegetables, leftovers from last week. "
    "He opens me at 3am hoping food spawned. Loyal, optimistic, low maintenance. "
    "Date him — I'm tired."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
