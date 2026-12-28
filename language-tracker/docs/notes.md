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