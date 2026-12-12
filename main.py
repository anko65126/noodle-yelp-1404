"""Instant-noodle Yelp review entry: one line to /output/entry.txt."""
import os

STARS = 2
PACKET_NUMBER = 4
HOUR = "2:07 a.m."

def review():
    return (
        f"{STARS} stars: packet number {PACKET_NUMBER} this week, boiled at {HOUR} "
        "in Tuesday's unwashed mug, nine hours before his deadline; "
        "he calls me dinner; the prosecution has entered me as Exhibit A."
    )

def main():
    text = review()
    assert 1 <= len(text) <= 199, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)

if __name__ == "__main__":
    main()
