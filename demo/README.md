# Spend demo

Summarize a CSV of expenses with Python 3. The command prints each category's
total in descending order, followed by the grand total.

```sh
python3 spend.py expenses.csv
```

The first row must be `date,category,amount,note`. Dates use `YYYY-MM-DD`,
categories must be nonempty, and amounts must be finite numbers. A note can be
empty. Quote a note if it contains a comma. The command reports missing files
and identifies the starting line of an invalid CSV row.

Run the tests with `python3 -m unittest`.
