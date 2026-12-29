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
- an option that is not typed is `None`, so `if args.title:` means "if the title was typed", not "if it is correct"

### Adding a second subcommand (invented example)
A pizzeria with two commands: `menu` shows the pizzas, `order` orders one.

```py
def build_parser():
    # 1. the pizzeria
    parser = argparse.ArgumentParser(description="My pizzeria")

    # 2. the counter: it holds all the commands. Created only once
    subparsers = parser.add_subparsers(dest="command", required=True)

    # 3. first command, with its own option
    menu_parser = subparsers.add_parser("menu", help="show the pizzas")
    menu_parser.add_argument("--max-price", type=int)

    # 4. second command, with its own options
    order_parser = subparsers.add_parser("order", help="order a pizza")
    order_parser.add_argument("--pizza", required=True)
    order_parser.add_argument("--quantity", type=int, default=1)
    order_parser.add_argument("--message", default="")

    # 5. the main parser already contains all the commands
    return parser
```

There are three different objects:

| Object | What it is | How many |
|---|---|---|
| `parser` | the whole program | one |
| `subparsers` | the container of the commands | one |
| `menu_parser`, `order_parser` | a single command | one for each command |

What I type and what I get in `args`:

| Command | Result |
|---|---|
| `menu` | `command='menu', max_price=None` |
| `order --pizza Diavola --quantity 2` | `command='order', pizza='Diavola', quantity=2, message=''` |
| `order` | error: `--pizza` is required |
| `menu --pizza Diavola` | error: `--pizza` belongs only to `order` |

To add a command I always repeat the same two steps:
1. `new_parser = subparsers.add_parser("name")` creates the command
2. `new_parser.add_argument("--option")` adds an option to that command

In this project `list` is like `menu` and `add` is like `order`.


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

### Filtering rows
[pandas - How do I select a subset of a DataFrame?](https://pandas.pydata.org/docs/getting_started/intro_tutorials/03_subset_data.html)
```py
df = df[df["language"] == "German"]
```
- the condition inside the brackets is `True` or `False` for each row, and only the `True` rows are kept
- `df["language"].str.lower()` makes the whole column lowercase. Comparing it with a lowercase value ignores the capital letters
- if no row matches, the result is an empty table and not an error, so I check `df.empty`

### Summing columns
[pandas - DataFrame.sum](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sum.html)
```py
df["total"] = df[ACTIVITIES].sum(axis=1)
```
- a list of names selects more columns at once
- `axis=1` sums along the row. The default `axis=0` sums each column
- the new column exists only in memory: it reaches the CSV only if I save the table

### Printing the whole table
`print(df)` can hide some columns with `...`. `print(df.to_string(index=False))` shows them all, without the row index.

### Seed
Initial data used only the first time, when the CSV doesn't exist yet. `load_data()` checks the file, not the seed: the seed is always there because it's written in the code.

## Project structure
### main()
[Python - `__main__`](https://docs.python.org/3/library/__main__.html)
```py
if __name__ == "__main__":
    main()
```
`def main():` only defines the function, this block calls it. It runs when I start the file directly, not when another file imports it.

`main.py` only reads the command and calls the right function. The work is done in the helpers.

### return and sys.exit()
`return` leaves the function, `sys.exit()` closes the whole program. The code after a `return` is never reached.

### pathlib
[Python - pathlib](https://docs.python.org/3/library/pathlib.html)
`Path(__file__).resolve().parent` is the folder of the current file, so the path works from any folder. `helpers/path_const.py` is one level deeper than the project folder, so it needs `.parent.parent`.

### Circular imports
If `main.py` imports the helpers and the helpers import from `main.py`, each file needs the other before it has finished loading, and Python raises an `ImportError`. Shared values like `csv_path` go in a separate file.
