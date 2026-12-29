import argparse
from datetime import date

# argparse
def build_parser():
    parser = argparse.ArgumentParser(
        description="This program keeps track of my study time",
    )
    subparser = parser.add_subparsers(dest="command", required=True)
    
    list_subparser = subparser.add_parser("list", help="show the study sessions")
    list_subparser.add_argument("--language")
    
    add_subparser = subparser.add_parser("add", help="add daily activities")
    add_subparser.add_argument('-d', '--day', type=valid_day, default=date.today().isoformat())
    add_subparser.add_argument('-lg','--language', required=True)
    add_subparser.add_argument('-s','--speaking', type=minutes, default=0)
    add_subparser.add_argument('-lt','--listening', type=minutes, default=0)
    add_subparser.add_argument('-r','--reading', type=minutes, default=0)
    add_subparser.add_argument('-w','--writing', type=minutes, default=0) 
    add_subparser.add_argument('-v','--vocabulary', type=minutes, default=0)
    add_subparser.add_argument('-g','--grammar', type=minutes, default=0)
    add_subparser.add_argument('-n','--notes', default="")
    
    return parser


# helper funtions
def minutes(text):
    """Accept only whole numbers from 0 up."""
    number = int(text)
    if number < 0:
        raise argparse.ArgumentTypeError("minutes must be 0 or more")
    return number


def valid_day(text):
    """checks if a date is valid"""
    try:
        day = date.fromisoformat(text)
        return day.isoformat()
    except ValueError:
        raise argparse.ArgumentTypeError("The date must be like 2026-12-28")


