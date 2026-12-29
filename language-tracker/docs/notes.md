# Notes from this project

## Argparse
[Python - argparse](https://docs.python.org/3/library/argparse.html#module-argparse)
It makes it easy to write user-friendly command-line interfaces. The program defines what arguments it requires, and argparse will figure out how to parse those out of sys.argv. 
The argparse module also automatically generates help and usage messages. The module will also issue errors when users give the program invalid arguments.

snippet from the docs
```py
parser = argparse.ArgumentParser(
    prog='ProgramName',
    description='What the program does',
    epilog='Text at the bottom of help'
)
```
### add_argument() method
`ArgumentParser.add_argument(name or flags..., *[, action][, nargs][, const][, default][, type][, choices][, required][, help][, metavar][, dest][, deprecated])`
Define how a single command-line argument should be parsed. Each parameter has its own more detailed description

### Subcommands
[Python - Subcommands](https://docs.python.org/3/library/argparse.html#subcommands)
A subcommand is the word after the program's name, like `add` in `git add`. Each one has its own parser, with its own options.

```py
parser = argparse.ArgumentParser(description="My library")
subparsers = parser.add_subparsers(dest="command", required=True)

lend_parser = subparsers.add_parser("lend", help="lend a book")
lend_parser.add_argument("--title", required=True)
lend_parser.add_argument("--days", type=int, default=30)

args = parser.parse_args()

if args.command == "lend":
    lend_book(args)
```
- `dest="command"` saves the chosen word in `args.command`
- `parse_args()` returns the values, so its result must be saved in a variable
- without `nargs=1` an option gives a single value, with it a list: `20` instead of `[20]`


## Pandas
### pandas.DataFrame.to_csv()
Write object to a comma-separated values (csv) file.

By default, the resulting file includes row index and column headers. Supports customization of delimiter, encoding, compression, and more. 
The output can be written to a file path, file-like buffer, or returned as a string.

- `index=False` leaves out the row index, which would become a column without a name
- `mode="x"` creates the file only if it doesn't exist, otherwise it raises an error. The default `"w"` overwrites it
- it writes the whole table, so to change the data: load, modify, save

### pandas.read_csv()
[pandas - read_csv](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
Read a CSV file into a DataFrame.

With `keep_default_na=False` the empty notes stay `""` instead of becoming `NaN`.

### Creating a DataFrame
- all the lists must have the same length, otherwise: `ValueError: All arrays must be of the same length`
- a single value, like `"day": "2026-12-28"`, is repeated on every row
- `if not df` raises a `ValueError`, because a table is neither true nor false. To check if it's empty: `df.empty`

### Seed
Initial data used only the first time, when the CSV doesn't exist yet. `load_data()` checks the file, not the seed: the seed is always there because it's written in the code.

## Project structure
### pathlib
[Python - pathlib](https://docs.python.org/3/library/pathlib.html)
`Path(__file__).resolve().parent` is the folder of the current file, so the path works from any folder. `helpers/path_const.py` is one level deeper than the project folder, so it needs `.parent.parent`.

### Circular imports
If `main.py` imports the helpers and the helpers import from `main.py`, each file needs the other before it has finished loading, and Python raises an `ImportError`. Shared values like `csv_path` go in a separate file.
