import os

REVIEW = (
    "Two stars: packet four this week, boiled at 2:07 a.m. in Tuesday's "
    "unwashed mug, and he calls me dinner while the fridge holds real "
    "food saved for guests who, in 41 days, have never once come."
)


def emit():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    emit()
