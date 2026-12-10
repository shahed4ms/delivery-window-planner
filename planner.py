"""Find the minimum number of delivery slots covering all customer windows."""
import argparse
import csv
from pathlib import Path


def read_windows(path):
    with path.open(newline="", encoding="utf-8") as stream:
        rows = csv.DictReader(stream, strict=True)
        if rows.fieldnames != ["start", "end"]:
            raise ValueError("expected CSV header start,end")
        for row in rows:
            try:
                start, end = int(row["start"]), int(row["end"])
                if None in row or not 0 <= start <= end <= 1439:
                    raise ValueError
            except (ValueError, TypeError):
                raise ValueError(f"line {rows.line_num}: expected 0 <= start <= end <= 1439") from None
            yield start, end


def plan(windows):
    slots = []
    for start, end in sorted(windows, key=lambda window: window[1]):
        if not slots or start > slots[-1]:
            slots.append(end)
    return slots


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        slots = plan(read_windows(args.csv))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"{error}\n")
    for minute in slots:
        print(f"{minute // 60:02d}:{minute % 60:02d}")


if __name__ == "__main__":
    main()
