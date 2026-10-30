"""Functions for working with dates."""

from datetime import datetime, date, timedelta
import string


def convert_to_datetime(date_val: str) -> datetime:
    """Converts a string in a datetime format to object
    of class datetime"""
    for digit in date_val:
        if digit not in string.digits:
            splitter = digit
    try:
        if splitter == "/":
            raise ValueError("Unable to convert value to datetime.")
        return datetime.strptime(date_val, f"%d{splitter}%m{splitter}%Y")
    except:
        raise ValueError("Unable to convert value to datetime.")


def get_days_between(first: datetime, last: datetime) -> int:
    """Calculates the number of days between 2 timepoints"""
    if not (isinstance(first, datetime) and isinstance(last, datetime)):
        raise TypeError("Datetimes required.")
    diff = abs(first - last)
    return diff.days


def get_day_of_week_on(date_val: datetime) -> str:
    """Calculates the day of the week given a certain date"""
    if not isinstance(date_val, datetime):
        raise TypeError("Datetime required.")
    str_date_val = str(date_val)
    # date_val = datetime.strftime("%Y-%m-%d")
    date_val = datetime.strptime(str_date_val, "%A, %d %b %Y %H:%M:%S ")
    date_val = str(date_val)
    date_val = datetime.strptime(date_val, "%A, %d %b %Y ")
    comma_loc = date_val.find(",")
    return date_val[:comma_loc]


def get_current_age(birthdate: date) -> int:
    """Calculates the age of someone in years"""
    if not isinstance(birthdate, date):
        raise TypeError("Date required.")
    today = date.today()
    year = today.year
    age = year - birthdate.year
    if birthdate.month > today.month:
        age -= 1
    elif birthdate.month == today.month and birthdate.day > today.day:
        age -= 1
    return age


def days_of_month(month: int) -> int:
    if month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        return 29
    else:
        return 31


if __name__ == '__main__':
    print(get_day_of_week_on(datetime(2023, 1, 1)))
