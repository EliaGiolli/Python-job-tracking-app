from helpers.pandas_helpers import load_data, save_data
import pandas as pd


ACTIVITIES = [
    "speaking", 
    "listening", 
    "reading", 
    "writing", 
    "vocabulary", 
    "grammar"
]

# Functions for the argparser
def add_rows(args):
    """Add a new session at the end of the table."""
    df = load_data()

    # new id: 1 if the table is empty, otherwise the highest id + 1
    if df.empty:
        new_id = 1
    else:
        new_id = df["id"].max() + 1
    # new_row: a dictionary with all the columns
    new_row = {
        "id": new_id,
        "day": args.day,
        "language": args.language,
        "speaking": args.speaking,
        "reading": args.reading,
        "writing": args.writing,
        "listening": args.listening,
        "vocabulary": args.vocabulary,
        "grammar": args.grammar,
        "notes": args.notes
    }
    # add the row to the table
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    # save, then print a confirmation
    save_data(df)
    print(f"Session {new_id} added")

def list_rows(args):
    """ Shwow the sessions with their total time"""
    df = load_data()

    # keep only the rows with the provided language
    if args.language:
        df = df[df["language"].str.lower() == args.language.lower()]
    
    # print out a clear message and stop
    if df.empty:
        print("No session found")
        return
    # create the "total" col by summing activities
    df["total"] = df[ACTIVITIES].sum(axis=1)
    # print out the table
    print(df.to_string(index=False))


def update_rows(args):
    """Change only the fields typed by the user."""
    df = load_data()

    if args.id not in df["id"].values:
        print(f"Session {args.id} not found")
        return

    # collect only the typed options
    changes = {}
    for column in ["day", "language", "notes"] + ACTIVITIES:
        value = getattr(args, column)
        if value is not None:
            changes[column] = value

    if not changes:
        print("No changes detected")
        return

    # changes the rows with the updated ones
    for column, value in changes.items():
        df.loc[df["id"] == args.id, column] = value
    save_data(df)
    print("The changes are successfully saved")

def delete_rows(args):
    """Delete a session after asking for confirmation."""
    df = load_data()

    if args.id not in df["id"].values:
        print(f"Session {args.id} not found")
        return

    # show the session before asking
    session = df[df["id"] == args.id]
    print(session.to_string(index=False))

    # only "y" deletes, any other answer stops
    answer = input(f"Delete session {args.id}? [y/N] ")
    if answer.strip().lower() != "y":
        print("Nothing was deleted")
        return

    # keep all the rows except the one with this id
    df = df[df["id"] != args.id]
    save_data(df)
    print(f"Session {args.id} deleted")
