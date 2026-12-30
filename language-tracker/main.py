from helpers.argparser_helpers import build_parser
from helpers.command_helpers import list_rows, add_rows, update_rows, delete_rows, log_rows


def main():
    args = build_parser().parse_args()

    if args.command == "list":
        list_rows(args)
    elif args.command == "add":
        add_rows(args)
    elif args.command == "update":
        update_rows(args)
    elif args.command == "delete":
        delete_rows(args)
    elif args.command == "log":
        log_rows()


if __name__ == "__main__":
    main()