"""Entry program: one noodle pack reviews its human, to /output/entry.txt."""
from pathlib import Path

RATING = "2 stars"
DETAIL = "packet four this week, boiled at 2:07 a.m. in Tuesday's unwashed mug"

def noodle_review():
    return (
        f"{RATING}: {DETAIL}, nine hours before his deadline; "
        "he calls me dinner; the prosecution has entered me as Exhibit A."
    )

def main():
    line = noodle_review()
    assert 1 <= len(line) <= 199
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(line, encoding="utf-8")

if __name__ == "__main__":
    main()
