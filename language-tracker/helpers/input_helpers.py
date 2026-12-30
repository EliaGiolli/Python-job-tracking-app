from helpers.argparser_helpers import minutes, valid_day
from helpers.activities_const import ACTIVITIES
import argparse
from datetime import date


def ask_minutes(activity):
    """Ask again until the answer is valid. Enter means 0."""
    while True:
        text = input(f"{activity} minutes [0]: ").strip()
        if not text:
            return 0
        try:
            return minutes(text)
        except (ValueError, argparse.ArgumentTypeError):
            print("Type a whole number from 0 up")


def ask_day():
    """Ask again until the date is valid. Enter means today."""
    while True:
        text = input("Day [today]: ").strip()
        if not text:
            return date.today().isoformat()
        try:
            return valid_day(text)
        except argparse.ArgumentTypeError as error:
            print(error)


def ask_session(language):
    """Ask the details of one session and return them."""
    session = {"day": ask_day(), "language": language}
    for activity in ACTIVITIES:
        session[activity] = ask_minutes(activity)
    session["notes"] = input("Notes: ").strip()
    return session