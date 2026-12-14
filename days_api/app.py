"""This file defines the API routes."""

# pylint: disable = no-name-in-module
import string
from datetime import datetime, date

from flask import Flask, Response, request, jsonify

from date_functions import (convert_to_datetime, get_day_of_week_on,
                            get_days_between, get_current_age)

app_history = []

app = Flask(__name__)


def add_to_history(current_request):
    """Adds a route to the app history."""
    app_history.append({
        "method": current_request.method,
        "at": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "route": current_request.endpoint
    })


def clear_history():
    """Clears the app history."""
    app_history.clear()


@app.route("/weekday", methods=["POST"])
def weekday():
    time_of_date = request.json
    if 'date' not in time_of_date:
        return jsonify({"error": "Missing required data."}), 400
    date = time_of_date['date']
    if not date:
        return jsonify({"error": "Missing required data."}), 400
    if not isinstance(date, str):
        return jsonify({"error": "Unable to convert value to datetime."}), 400
    elif date.count(".") != 2:
        return jsonify({"error": "Unable to convert value to datetime."}), 400
    try:
        date = convert_to_datetime(date)
    except:
        return jsonify({"error": "Unable to convert value to datetime."}), 400
    day = get_day_of_week_on(date)
    add_to_history(request)
    return jsonify({"weekday": day}), 200


def returns_day_of_given_date(the_date: datetime):
    """Returns the weekday of a given date"""
    return get_day_of_week_on(the_date)


@app.route("/between", methods=["POST"])
def between():
    """Calculates the days between 2 given dates"""
    dates = request.json
    if not dates:
        return jsonify({"error": "Missing required data."}), 400
    elif len(dates) != 2:
        return jsonify({"error": "Missing required data."}), 400
    elif "first" not in dates or "last" not in dates:
        return jsonify({"error": "Missing required data."}), 400
    first = dates['first']
    last = dates['last']
    if not isinstance(first, str) or not isinstance(last, str):
        return jsonify({"error": "Unable to convert value to datetime."}), 400
    elif first.count(".") != 2 or last.count(".") != 2:
        return jsonify({"error": "Unable to convert value to datetime."}), 400
    try:
        first = convert_to_datetime(first)
        last = convert_to_datetime(last)
    except:
        return jsonify({"error": "Unable to convert value to datetime."}), 400
    add_to_history(request)
    return jsonify({"days": get_days_between(first, last)})


@app.route("/history", methods=["GET", "DELETE"])
def history():
    """Checks the app's history"""
    if request.method == "DELETE":
        clear_history()
        return jsonify({"status": "History cleared"})
    number = request.args.get("number", "5")
    for dig in number:
        if dig not in string.digits:
            return jsonify({"error": "Number must be an integer between 1 and 20."}), 400
    try:
        number = int(number)
    except:
        return jsonify({"error": "Number must be an integer between 1 and 20."}), 400
    if 1 <= number <= 20:
        add_to_history(request)
        app_history_reverse = app_history[::-1]
        return jsonify(app_history_reverse[:number])
    else:
        return jsonify({"error": "Number must be an integer between 1 and 20."}), 400


@app.route("/current_age", methods=["GET"])
def get_age():
    """Calculates the user's age"""
    birthdate = request.args.get("date")
    if birthdate:
        if birthdate.count("-") != 2:
            return jsonify({"error": "Value for date parameter is invalid."}), 400
        try:
            birthdate = datetime.strptime(birthdate, "%Y-%m-%d")
        except:
            return jsonify({"error": "Value for date parameter is invalid."}), 400
        birthdate = birthdate.date()

        add_to_history(request)

        return jsonify({"current_age": get_current_age(birthdate)}), 200
    return jsonify({"error": "Date parameter is required."}), 400


@app.get("/")
def index():
    """Returns an API welcome messsage."""
    return jsonify({"message": "Welcome to the Days API."})


if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(port=8080, debug=True)
