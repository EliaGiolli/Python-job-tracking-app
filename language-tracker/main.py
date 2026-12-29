from helpers.argparser_helpers import build_parser
from helpers.command_helpers import list_rows


def main():
    args = build_parser().parse_args()

    if args.command == "list":
        list_rows(args)


if __name__ == "__main__":
    main()