"""
diet_model.py - AI Diet Planner
Core logic: BMI, TDEE, macro calculation, meal plan generation & filtering.
"""

import math
import random
from typing import Optional

# ─────────────────────────────────────────────────────────────────────────────
# FOOD DATABASE
# Each entry: { name, cal (per 100g/serving), carbs, protein, fat,
#               type (veg/non-veg/vegan), meal, tags }
# ─────────────────────────────────────────────────────────────────────────────
FOOD_DB = [
    # ── Breakfast ────────────────────────────────────────────────────────────
    {"name": "Oats Porridge",       "cal": 150, "carbs": 27, "protein": 5,  "fat": 3,  "type": "vegan",   "meal": "breakfast", "tags": ["gluten"]},
    {"name": "Poha",                "cal": 180, "carbs": 35, "protein": 4,  "fat": 3,  "type": "vegan",   "meal": "breakfast", "tags": []},
    {"name": "Idli (2 pcs)",        "cal": 140, "carbs": 30, "protein": 4,  "fat": 0,  "type": "vegan",   "meal": "breakfast", "tags": []},
    {"name": "Dosa",                "cal": 170, "carbs": 30, "protein": 4,  "fat": 4,  "type": "vegan",   "meal": "breakfast", "tags": []},
    {"name": "Upma",                "cal": 200, "carbs": 32, "protein": 5,  "fat": 6,  "type": "vegan",   "meal": "breakfast", "tags": ["gluten"]},
    {"name": "Whole Wheat Toast",   "cal": 130, "carbs": 24, "protein": 5,  "fat": 2,  "type": "vegan",   "meal": "breakfast", "tags": ["gluten"]},
    {"name": "Boiled Eggs (2)",     "cal": 155, "carbs": 1,  "protein": 13, "fat": 11, "type": "non-veg", "meal": "breakfast", "tags": ["egg"]},
    {"name": "Scrambled Eggs",      "cal": 200, "carbs": 2,  "protein": 14, "fat": 15, "type": "non-veg", "meal": "breakfast", "tags": ["egg", "dairy"]},
    {"name": "Greek Yogurt Bowl",   "cal": 130, "carbs": 10, "protein": 17, "fat": 0,  "type": "veg",     "meal": "breakfast", "tags": ["dairy"]},
    {"name": "Paneer Paratha",      "cal": 280, "carbs": 35, "protein": 10, "fat": 10, "type": "veg",     "meal": "breakfast", "tags": ["gluten", "dairy"]},
    {"name": "Banana Smoothie",     "cal": 180, "carbs": 35, "protein": 4,  "fat": 2,  "type": "vegan",   "meal": "breakfast", "tags": []},
    {"name": "Moong Dal Chilla",    "cal": 160, "carbs": 22, "protein": 9,  "fat": 4,  "type": "vegan",   "meal": "breakfast", "tags": []},
    {"name": "Besan Chilla",        "cal": 170, "carbs": 20, "protein": 10, "fat": 5,  "type": "vegan",   "meal": "breakfast", "tags": []},
    {"name": "Chicken Sandwich",    "cal": 310, "carbs": 30, "protein": 25, "fat": 8,  "type": "non-veg", "meal": "breakfast", "tags": ["gluten"]},
    {"name": "Fruit Bowl",          "cal": 120, "carbs": 28, "protein": 2,  "fat": 0,  "type": "vegan",   "meal": "breakfast", "tags": []},
    {"name": "Rava Idli",           "cal": 155, "carbs": 28, "protein": 4,  "fat": 3,  "type": "vegan",   "meal": "breakfast", "tags": []},
    {"name": "Peanut Butter Toast", "cal": 280, "carbs": 28, "protein": 10, "fat": 16, "type": "vegan",   "meal": "breakfast", "tags": ["gluten", "peanut"]},

    # ── Lunch ─────────────────────────────────────────────────────────────────
    {"name": "Dal Rice",            "cal": 380, "carbs": 65, "protein": 14, "fat": 5,  "type": "vegan",   "meal": "lunch", "tags": []},
    {"name": "Rajma Chawal",        "cal": 420, "carbs": 72, "protein": 16, "fat": 6,  "type": "vegan",   "meal": "lunch", "tags": []},
    {"name": "Chole Roti",          "cal": 390, "carbs": 60, "protein": 15, "fat": 8,  "type": "vegan",   "meal": "lunch", "tags": ["gluten"]},
    {"name": "Paneer Butter Masala + Roti", "cal": 480, "carbs": 52, "protein": 18, "fat": 18, "type": "veg", "meal": "lunch", "tags": ["dairy", "gluten"]},
    {"name": "Chicken Curry + Rice","cal": 520, "carbs": 50, "protein": 35, "fat": 15, "type": "non-veg", "meal": "lunch", "tags": []},
    {"name": "Fish Curry + Rice",   "cal": 490, "carbs": 52, "protein": 30, "fat": 12, "type": "non-veg", "meal": "lunch", "tags": ["fish"]},
    {"name": "Vegetable Biryani",   "cal": 400, "carbs": 68, "protein": 10, "fat": 10, "type": "vegan",   "meal": "lunch", "tags": []},
    {"name": "Egg Fried Rice",      "cal": 450, "carbs": 60, "protein": 16, "fat": 14, "type": "non-veg", "meal": "lunch", "tags": ["egg"]},
    {"name": "Palak Paneer + Chapati","cal": 440, "carbs": 50, "protein": 20, "fat": 16,"type": "veg",    "meal": "lunch", "tags": ["dairy", "gluten"]},
    {"name": "Lentil Soup + Bread", "cal": 340, "carbs": 52, "protein": 18, "fat": 5,  "type": "vegan",   "meal": "lunch", "tags": ["gluten"]},
    {"name": "Tofu Stir Fry + Rice","cal": 380, "carbs": 48, "protein": 18, "fat": 10, "type": "vegan",   "meal": "lunch", "tags": []},
    {"name": "Chicken Biryani",     "cal": 550, "carbs": 62, "protein": 32, "fat": 16, "type": "non-veg", "meal": "lunch", "tags": []},
    {"name": "Mixed Veg Khichdi",   "cal": 350, "carbs": 58, "protein": 12, "fat": 7,  "type": "vegan",   "meal": "lunch", "tags": []},
    {"name": "Egg Curry + Rice",    "cal": 480, "carbs": 52, "protein": 22, "fat": 16, "type": "non-veg", "meal": "lunch", "tags": ["egg"]},
    {"name": "Sambar Rice",         "cal": 360, "carbs": 62, "protein": 12, "fat": 5,  "type": "vegan",   "meal": "lunch", "tags": []},
    {"name": "Mutter Paneer + Rice","cal": 460, "carbs": 55, "protein": 18, "fat": 16, "type": "veg",     "meal": "lunch", "tags": ["dairy"]},

    # ── Dinner ────────────────────────────────────────────────────────────────
    {"name": "Moong Dal Soup + Roti",  "cal": 280, "carbs": 42, "protein": 14, "fat": 4,  "type": "vegan",   "meal": "dinner", "tags": ["gluten"]},
    {"name": "Grilled Chicken + Salad","cal": 350, "carbs": 10, "protein": 40, "fat": 14, "type": "non-veg", "meal": "dinner", "tags": []},
    {"name": "Grilled Fish + Veg",     "cal": 320, "carbs": 12, "protein": 35, "fat": 10, "type": "non-veg", "meal": "dinner", "tags": ["fish"]},
    {"name": "Paneer Tikka + Salad",   "cal": 350, "carbs": 15, "protein": 22, "fat": 18, "type": "veg",     "meal": "dinner", "tags": ["dairy"]},
    {"name": "Vegetable Khichdi",      "cal": 300, "carbs": 50, "protein": 10, "fat": 6,  "type": "vegan",   "meal": "dinner", "tags": []},
    {"name": "Dal Tadka + 2 Chapati",  "cal": 340, "carbs": 50, "protein": 14, "fat": 7,  "type": "vegan",   "meal": "dinner", "tags": ["gluten"]},
    {"name": "Chicken Soup + Toast",   "cal": 290, "carbs": 22, "protein": 28, "fat": 8,  "type": "non-veg", "meal": "dinner", "tags": ["gluten"]},
    {"name": "Tofu & Veg Stir Fry",   "cal": 280, "carbs": 20, "protein": 18, "fat": 12, "type": "vegan",   "meal": "dinner", "tags": []},
    {"name": "Egg Bhurji + Roti",      "cal": 360, "carbs": 32, "protein": 18, "fat": 16, "type": "non-veg", "meal": "dinner", "tags": ["egg", "gluten"]},
    {"name": "Veg Quinoa Bowl",        "cal": 310, "carbs": 45, "protein": 12, "fat": 8,  "type": "vegan",   "meal": "dinner", "tags": []},
    {"name": "Chickpea Curry + Rice",  "cal": 390, "carbs": 62, "protein": 15, "fat": 8,  "type": "vegan",   "meal": "dinner", "tags": []},
    {"name": "Baked Chicken + Potato", "cal": 420, "carbs": 28, "protein": 38, "fat": 14, "type": "non-veg", "meal": "dinner", "tags": []},
    {"name": "Mushroom Masala + Roti", "cal": 310, "carbs": 42, "protein": 10, "fat": 8,  "type": "vegan",   "meal": "dinner", "tags": ["gluten"]},
    {"name": "Tuna Salad Bowl",        "cal": 280, "carbs": 8,  "protein": 36, "fat": 10, "type": "non-veg", "meal": "dinner", "tags": ["fish"]},

    # ── Snacks ────────────────────────────────────────────────────────────────
    {"name": "Mixed Nuts (30g)",    "cal": 180, "carbs": 6,  "protein": 5,  "fat": 16, "type": "vegan",   "meal": "snack", "tags": ["nuts"]},
    {"name": "Banana",              "cal": 90,  "carbs": 22, "protein": 1,  "fat": 0,  "type": "vegan",   "meal": "snack", "tags": []},
    {"name": "Apple",               "cal": 80,  "carbs": 20, "protein": 0,  "fat": 0,  "type": "vegan",   "meal": "snack", "tags": []},
    {"name": "Roasted Chana",       "cal": 120, "carbs": 18, "protein": 7,  "fat": 3,  "type": "vegan",   "meal": "snack", "tags": []},
    {"name": "Buttermilk",          "cal": 60,  "carbs": 6,  "protein": 4,  "fat": 1,  "type": "veg",     "meal": "snack", "tags": ["dairy"]},
    {"name": "Sprout Salad",        "cal": 100, "carbs": 14, "protein": 8,  "fat": 1,  "type": "vegan",   "meal": "snack", "tags": []},
    {"name": "Boiled Egg",          "cal": 78,  "carbs": 0,  "protein": 6,  "fat": 5,  "type": "non-veg", "meal": "snack", "tags": ["egg"]},
    {"name": "Protein Bar",         "cal": 200, "carbs": 22, "protein": 15, "fat": 6,  "type": "veg",     "meal": "snack", "tags": ["dairy", "gluten"]},
    {"name": "Coconut Water",       "cal": 46,  "carbs": 9,  "protein": 2,  "fat": 0,  "type": "vegan",   "meal": "snack", "tags": []},
    {"name": "Peanut Butter (2tbsp)","cal": 190,"carbs": 7,  "protein": 8,  "fat": 16, "type": "vegan",   "meal": "snack", "tags": ["peanut"]},
    {"name": "Makhana (30g)",       "cal": 110, "carbs": 20, "protein": 4,  "fat": 1,  "type": "vegan",   "meal": "snack", "tags": []},
    {"name": "Fruit Salad",         "cal": 100, "carbs": 24, "protein": 1,  "fat": 0,  "type": "vegan",   "meal": "snack", "tags": []},
    {"name": "Whey Protein Shake",  "cal": 150, "carbs": 8,  "protein": 25, "fat": 2,  "type": "veg",     "meal": "snack", "tags": ["dairy"]},
    {"name": "Dark Chocolate (20g)","cal": 110, "carbs": 12, "protein": 2,  "fat": 7,  "type": "vegan",   "meal": "snack", "tags": []},
    {"name": "Vegetable Soup",      "cal": 80,  "carbs": 12, "protein": 3,  "fat": 2,  "type": "vegan",   "meal": "snack", "tags": []},
]


# ─────────────────────────────────────────────────────────────────────────────
# 1. BMI
# ─────────────────────────────────────────────────────────────────────────────
def calculate_bmi(weight_kg: float, height_cm: float) -> dict:
    h_m = height_cm / 100
    bmi = round(weight_kg / (h_m ** 2), 1)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return {"bmi": bmi, "category": category}


# ─────────────────────────────────────────────────────────────────────────────
# 2. TDEE  (Harris-Benedict + activity multiplier)
# ─────────────────────────────────────────────────────────────────────────────
def calculate_tdee(age: int, gender: str, weight_kg: float, height_cm: float, activity: str) -> int:
    if gender == "male":
        bmr = 88.36 + 13.4 * weight_kg + 4.8 * height_cm - 5.7 * age
    else:
        bmr = 447.6 + 9.2 * weight_kg + 3.1 * height_cm - 4.3 * age

    multipliers = {"low": 1.375, "medium": 1.55, "high": 1.725}
    return int(bmr * multipliers.get(activity, 1.55))


# ─────────────────────────────────────────────────────────────────────────────
# 3. Target calories based on goal
# ─────────────────────────────────────────────────────────────────────────────
def target_calories(tdee: int, goal: str) -> int:
    adjustments = {"weight_loss": -500, "maintenance": 0, "weight_gain": +400}
    return tdee + adjustments.get(goal, 0)


# ─────────────────────────────────────────────────────────────────────────────
# 4. Macro targets
# ─────────────────────────────────────────────────────────────────────────────
def macro_targets(calories: int, goal: str) -> dict:
    """Return grams of carbs / protein / fat."""
    splits = {
        "weight_loss":  {"carbs": 0.40, "protein": 0.35, "fat": 0.25},
        "maintenance":  {"carbs": 0.50, "protein": 0.25, "fat": 0.25},
        "weight_gain":  {"carbs": 0.50, "protein": 0.30, "fat": 0.20},
    }
    s = splits.get(goal, splits["maintenance"])
    return {
        "carbs":   round(calories * s["carbs"]   / 4),
        "protein": round(calories * s["protein"] / 4),
        "fat":     round(calories * s["fat"]     / 9),
    }


# ─────────────────────────────────────────────────────────────────────────────
# 5. Meal calorie distribution
# ─────────────────────────────────────────────────────────────────────────────
MEAL_SPLIT = {"breakfast": 0.25, "lunch": 0.35, "dinner": 0.30, "snack": 0.10}


# ─────────────────────────────────────────────────────────────────────────────
# 6. Filter food items
# ─────────────────────────────────────────────────────────────────────────────
def _allowed_types(preference: str) -> list:
    if preference == "vegan":
        return ["vegan"]
    if preference == "veg":
        return ["vegan", "veg"]
    return ["vegan", "veg", "non-veg"]


def filter_foods(
    preference: str,
    allergies: list,
    available: Optional[list] = None,
) -> list:
    """Return food items matching diet preference and allergy constraints."""
    allowed = _allowed_types(preference)
    allergies_lower = [a.lower().strip() for a in allergies if a]

    result = []
    for food in FOOD_DB:
        if food["type"] not in allowed:
            continue
        if any(tag in allergies_lower for tag in food["tags"]):
            continue
        # available filter: if user listed items, only include matching
        if available:
            if not any(av.lower() in food["name"].lower() for av in available):
                pass  # still include — available list is aspirational, not strict
        result.append(food)
    return result


# ─────────────────────────────────────────────────────────────────────────────
# 7. Select best-fit meal
# ─────────────────────────────────────────────────────────────────────────────
def _pick_meal(candidates: list, target_cal: int, used_names: set) -> Optional[dict]:
    """Pick food item closest to target calories, not already used today."""
    eligible = [f for f in candidates if f["name"] not in used_names]
    if not eligible:
        eligible = candidates  # relax uniqueness if pool exhausted
    if not eligible:
        return None
    eligible = sorted(eligible, key=lambda f: abs(f["cal"] - target_cal))
    # add slight randomness among close candidates
    top = eligible[:4]
    return random.choice(top)


# ─────────────────────────────────────────────────────────────────────────────
# 8. Generate 7-day plan
# ─────────────────────────────────────────────────────────────────────────────
def generate_plan(
    age: int,
    gender: str,
    weight_kg: float,
    height_cm: float,
    activity: str,
    goal: str,
    preference: str,
    allergies: list,
    available: Optional[list] = None,
) -> dict:
    bmi_data   = calculate_bmi(weight_kg, height_cm)
    tdee       = calculate_tdee(age, gender, weight_kg, height_cm, activity)
    target_cal = target_calories(tdee, goal)
    macros     = macro_targets(target_cal, goal)

    pool = filter_foods(preference, allergies, available)

    meals_pool = {m: [f for f in pool if f["meal"] == m] for m in MEAL_SPLIT}

    days = []
    day_names = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

    for day in day_names:
        used = set()
        plan = {}
        day_cal = 0
        day_carbs = day_protein = day_fat = 0

        for meal, frac in MEAL_SPLIT.items():
            t_cal = int(target_cal * frac)
            items = meals_pool[meal]
            picked = _pick_meal(items, t_cal, used)
            if picked:
                used.add(picked["name"])
                plan[meal] = {
                    "name":    picked["name"],
                    "cal":     picked["cal"],
                    "carbs":   picked["carbs"],
                    "protein": picked["protein"],
                    "fat":     picked["fat"],
                }
                day_cal     += picked["cal"]
                day_carbs   += picked["carbs"]
                day_protein += picked["protein"]
                day_fat     += picked["fat"]
            else:
                plan[meal] = None

        days.append({
            "day":        day,
            "meals":      plan,
            "total_cal":  day_cal,
            "total_carbs":   day_carbs,
            "total_protein": day_protein,
            "total_fat":     day_fat,
        })

    # today = day 0 for result page highlight
    today = days[0]

    return {
        "bmi":        bmi_data,
        "tdee":       tdee,
        "target_cal": target_cal,
        "macros":     macros,
        "today":      today,
        "week":       days,
        "goal":       goal,
        "preference": preference,
    }
