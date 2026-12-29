import argparse
import sys

# argparse
parse = argparse.ArgumentParser(
    # argparse retrieves the file's name from the system
    prog=sys.argv[0],
    description="This program keeps track of my study time",
    exit_on_error=True,
    add_help=True,
)
# with add_argument I will add as many flags as the columns of the CSV

parse.add_argument('-d', '--day')
parse.add_argument('-lg','--language')
parse.add_argument('-s','--speaking')
parse.add_argument('-lt','--listening')
parse.add_argument('-r','--reading')
parse.add_argument('-w','--writing') 
parse.add_argument('-v','--vocabulary')
parse.add_argument('-g','--grammar')
parse.add_argument('-n','--notes')

parse.parse_args()

# Pandas and CSV
