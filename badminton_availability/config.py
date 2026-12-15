from datetime import date
from pathlib import Path

import pytz

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
CHECKPOINT_DIR = DATA_DIR / "checkpoints"
AVAILABILITY_FILE = DATA_DIR / "availability.json"
HTML_FILE = BASE_DIR / "index.html"
EVENT_LINKS_FILE = BASE_DIR / "event_links.csv"
EVENT_LINKS_NO_DESCRIPTIONS_FILE = BASE_DIR / "event_links_no_descriptions.csv"

COURT_NUMBER = 3
NUM_WORKERS = 4
TIMEZONE = pytz.timezone("US/Eastern")
SOURCE_URL = "https://25livepub.collegenet.com/calendars/25live-woodpec-cal"
FEED_URL = f"{SOURCE_URL}.json"
FEED_PAGE_SIZE = 1000  # max events the feed returns per request
DAYS_SHOWN = 28  # days displayed on the site, starting today
# How far ahead to fetch. Always from today forward (not tied to the calendar's
# month view), and never less than DAYS_SHOWN so month boundaries are covered.
DAYS_AHEAD = max(42, DAYS_SHOWN)

OPERATING_HOURS = {
    "Monday": ("7am", "11pm"),
    "Tuesday": ("7am", "11pm"),
    "Wednesday": ("7am", "11pm"),
    "Thursday": ("7am", "11pm"),
    "Friday": ("7am", "8pm"),
    "Saturday": ("8am", "8pm"),
    "Sunday": ("8am", "8pm"),
}

SUMMER_HOURS_START = date(2026, 5, 12)
SUMMER_HOURS_END = date(2026, 8, 23)
SUMMER_OPERATING_HOURS = {
    "Monday": ("7am", "8pm"),
    "Tuesday": ("7am", "8pm"),
    "Wednesday": ("7am", "8pm"),
    "Thursday": ("7am", "8pm"),
    "Friday": ("7am", "8pm"),
    "Saturday": ("10am", "6pm"),
    "Sunday": ("10am", "6pm"),
}

WINTER_BREAK_START = date(2026, 12, 9)
WINTER_SPECIAL_HOURS_END = date(2026, 12, 18)
WINTER_SPECIAL_OPERATING_HOURS = {
    "Monday": ("7am", "7pm"),
    "Tuesday": ("7am", "7pm"),
    "Wednesday": ("7am", "7pm"),
    "Thursday": ("7am", "7pm"),
    "Friday": ("7am", "7pm"),
    "Saturday": ("10am", "6pm"),
    "Sunday": ("10am", "6pm"),
}

WINTER_CLOSED_START = date(2026, 12, 19)
WINTER_CLOSED_END = date(2027, 1, 3)

WINTER_RETURN_HOURS_START = date(2027, 1, 4)
WINTER_RETURN_HOURS_END = date(2027, 1, 10)
WINTER_RETURN_OPERATING_HOURS = {
    "Monday": ("8am", "8pm"),
    "Tuesday": ("8am", "8pm"),
    "Wednesday": ("8am", "8pm"),
    "Thursday": ("8am", "8pm"),
    "Friday": ("8am", "8pm"),
    "Saturday": ("10am", "6pm"),
    "Sunday": ("10am", "6pm"),
}


def get_operating_hours(current_date):
    if WINTER_CLOSED_START <= current_date <= WINTER_CLOSED_END:
        return None
    if WINTER_BREAK_START <= current_date <= WINTER_SPECIAL_HOURS_END:
        return WINTER_SPECIAL_OPERATING_HOURS
    if WINTER_RETURN_HOURS_START <= current_date <= WINTER_RETURN_HOURS_END:
        return WINTER_RETURN_OPERATING_HOURS
    if SUMMER_HOURS_START <= current_date <= SUMMER_HOURS_END:
        return SUMMER_OPERATING_HOURS
    return OPERATING_HOURS
