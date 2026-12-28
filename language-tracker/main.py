import argparse
import sys
import pandas as pd

# argparse
parse = argparse.ArgumentParser(
    # argparse retrieves the file's name from the system
    prog=sys.argv[0],
    description="This program keeps track of my study time",
    exit_on_error=True,
    add_help=True,
)
# with add_argument I will add as many flags as the columns of the CSV
parse.add_argument('-l', '--level', nargs=1)
parse.add_argument('-lg','--language', nargs=1)
parse.add_argument('-lt','--listening', nargs=1)
parse.add_argument('-r','--reading', nargs=1)
parse.add_argument('-w','--writing', nargs=1) 
parse.add_argument('-v','--vocabulary', nargs=1)
parse.add_argument('-g','--grammar', nargs=1)
parse.add_argument('-n','--notes', nargs=1)

parse.print_help()

