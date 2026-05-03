"""
app.py - AI Diet Planner
Flask application with routing and form processing.
"""

from flask import Flask, render_template, request, session, redirect, url_for
import os
from diet_model import generate_plan

app = Flask(__name__)
app.secret_key = os.urandom(24)


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/plan", methods=["POST"])
def plan():
    try:
        age        = int(request.form["age"])
        gender     = request.form["gender"]
        weight     = float(request.form["weight"])
        height     = float(request.form["height"])
        activity   = request.form["activity"]
        goal       = request.form["goal"]
        preference = request.form["preference"]

        # Multi-value: allergies checkboxes
        allergies  = request.form.getlist("allergies")

        # Available foods — comma-separated text input
        avail_raw  = request.form.get("available_foods", "").strip()
        available  = [x.strip() for x in avail_raw.split(",") if x.strip()] if avail_raw else None

        # Basic validation
        if not (1 <= age <= 120):
            raise ValueError("Age must be between 1 and 120.")
        if not (20 <= weight <= 300):
            raise ValueError("Weight must be between 20 and 300 kg.")
        if not (100 <= height <= 250):
            raise ValueError("Height must be between 100 and 250 cm.")

    except (KeyError, ValueError) as e:
        return render_template("index.html", error=str(e))

    result = generate_plan(
        age=age,
        gender=gender,
        weight_kg=weight,
        height_cm=height,
        activity=activity,
        goal=goal,
        preference=preference,
        allergies=allergies,
        available=available,
    )

    # Labels for display
    goal_labels = {
        "weight_loss": "Weight Loss",
        "maintenance": "Maintenance",
        "weight_gain": "Weight Gain",
    }
    activity_labels = {
        "low":    "Low (sedentary)",
        "medium": "Medium (moderately active)",
        "high":   "High (very active)",
    }
    pref_labels = {
        "veg":     "Vegetarian",
        "non-veg": "Non-Vegetarian",
        "vegan":   "Vegan",
    }

    user = {
        "age":        age,
        "gender":     gender.capitalize(),
        "weight":     weight,
        "height":     height,
        "activity":   activity_labels.get(activity, activity),
        "goal":       goal_labels.get(goal, goal),
        "preference": pref_labels.get(preference, preference),
        "allergies":  allergies,
    }

    return render_template("result.html", result=result, user=user)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
