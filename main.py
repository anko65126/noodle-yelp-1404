"""Write the noodle's one-line review to the output file."""

import os

REVIEW = (
    "Two stars: packet four this week, boiled at 2:07 a.m. in a mug still "
    "ringed with Tuesday's tea. He calls me dinner; the 9 a.m. deadline "
    "he is avoiding calls that a plan."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
