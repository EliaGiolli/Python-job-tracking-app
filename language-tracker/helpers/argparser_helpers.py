import argparse

# argparse
def build_parser():
    parser = argparse.ArgumentParser(
        description="This program keeps track of my study time",
    )
    subparser = parser.add_subparsers(dest="command", required=True)
    list_subparser = subparser.add_parser("list", help="show the study sessions")
    list_subparser.add_argument("--language")
    return parser


#
# parse.add_argument('-d', '--day')
# parse.add_argument('-lg','--language')
# parse.add_argument('-s','--speaking')
# parse.add_argument('-lt','--listening')
# parse.add_argument('-r','--reading')
# parse.add_argument('-w','--writing') 
# parse.add_argument('-v','--vocabulary')
# parse.add_argument('-g','--grammar')
# parse.add_argument('-n','--notes')






