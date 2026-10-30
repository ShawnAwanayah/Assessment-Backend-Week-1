"""This file defines the API routes."""

# pylint: disable = no-name-in-module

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


app.route("/weekday/<the_date>", methods=["POST"])


def returns_day_of_given_date(the_date: datetime):
    """Returns the weekday of a given date"""
    return get_day_of_week_on(the_date)


@app.route("/between<first>/<last>", methods=["POST"])
def calc_days_between(first, last):
    """Calculates the days between 2 given dates"""
    first = convert_to_datetime(first)
    last = convert_to_datetime(last)
    add_to_history(request)
    return jsonify({"days": get_days_between(first, last)})


@app.route("/history", methods=["GET", "DELETE"])
def look_at_history():
    """Checks the app's history"""
    if request.method == "DELETE":
        clear_history()
        return jsonify({"status": "History cleared"})
    number = request.args.get("number", "5")
    number = int(number)
    if 1 <= number <= 20:
        add_to_history(request)
        app_history_reverse = app_history[::-1]
        return jsonify(app_history_reverse[:number])


@app.route("/current_age", methods=["GET"])
def get_age():
    """Calculates the user's age"""
    if birthdate:
        birthdate = request.args.get("date")
        try:
            birthdate = date.strptime(birthdate, "%Y-%m-%d")
        except:
            return jsonify({"error": "Value for date parameter is invalid."}, 400)
        birthdate = birthdate.date()

        add_to_history(request)

        return jsonify({"current_age": get_current_age(birthdate)})
    return jsonify({"error": "Date parameter is required."})


@app.get("/")
def index():
    """Returns an API welcome messsage."""
    return jsonify({"message": "Welcome to the Days API."})


if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(port=8080, debug=True)
    # print(get_current_age(date(2003, 12, 4)))
