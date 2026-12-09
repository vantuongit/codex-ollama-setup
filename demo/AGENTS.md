# Project guide

## Project structure

- `spend.py` reads the expense CSV and prints totals.
- `expenses.csv` contains sample expenses.
- `test_spend.py` covers the CLI with `unittest`.
- `README.md` documents usage and the CSV format.

## Commands

- Run the demo with `python3 spend.py expenses.csv`.
- Run `python3 -m unittest` before finishing.

## Coding style

- Use 4 spaces for indentation and `snake_case` for functions and variables.
- Use `pathlib` for filesystem paths.
- Use the Python standard library only.
