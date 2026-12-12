"""Write the noodle's one-line review to /output/entry.txt."""

import os

REVIEW = (
    "Two stars. I am packet three this week, boiled at 2:07 a.m. in the mug "
    "from Tuesday, and he called me dinner while his 9 a.m. deadline sat open "
    "behind me. I seasoned the broth. He seasoned nothing."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
