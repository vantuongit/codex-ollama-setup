import csv
import sys
from collections import defaultdict
from datetime import date
from decimal import Decimal, DecimalException
from pathlib import Path


def read_totals(path):
    totals = defaultdict(Decimal)
    with path.open(encoding="utf-8", newline="") as source:
        rows = csv.reader(source, strict=True)
        line = 1
        try:
            if next(rows, None) != ["date", "category", "amount", "note"]:
                raise ValueError("expected header date,category,amount,note")

            while True:
                line = rows.line_num + 1
                row = next(rows, None)
                if row is None:
                    break
                if len(row) != 4:
                    raise ValueError("expected four columns")
                day, category, amount, _ = row
                try:
                    if date.fromisoformat(day).isoformat() != day:
                        raise ValueError
                except ValueError:
                    raise ValueError("expected a valid date in YYYY-MM-DD format") from None
                category = category.strip()
                if not category:
                    raise ValueError("category is required")
                try:
                    value = Decimal(amount)
                    if not value.is_finite():
                        raise DecimalException
                    totals[category] += value
                except DecimalException:
                    raise ValueError("amount must be a finite number") from None
        except (csv.Error, ValueError) as error:
            raise ValueError(f"line {line}: {error}") from error
    return totals


def main(args):
    if len(args) != 1:
        print("Usage: python3 spend.py expenses.csv", file=sys.stderr)
        return 2

    path = Path(args[0])
    try:
        totals = read_totals(path)
    except FileNotFoundError:
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f"Error: {path}: {error}", file=sys.stderr)
        return 1

    for category in sorted(totals, key=totals.get, reverse=True):
        print(f"{category}: {totals[category]:.2f}")
    print(f"Grand total: {sum(totals.values(), Decimal(0)):.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
