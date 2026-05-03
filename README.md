# 🥗 AI Diet Planner

A personalized nutrition planning web app built with Flask + Python. No external datasets needed — runs fully offline with a curated food database.

---

## Project Structure

```
diet_planner/
├── app.py                  ← Flask routes
├── diet_model.py           ← BMI, TDEE, macro & meal plan logic
├── requirements.txt
├── README.md
├── templates/
│   ├── index.html          ← Input form
│   └── result.html         ← Full diet plan results
└── static/
    └── css/
        └── style.css       ← Full custom styling
```

---

## How to Run

### 1. Create virtual environment
```bash
python -m venv venv

# macOS/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```
> Only Flask is required — no ML libraries, no dataset download needed.

### 3. Run the app
```bash
python app.py
```

Open: **http://localhost:5000**

---

## Features

| Feature | Details |
|---------|---------|
| BMI Calculator | Weight/height → BMI + category |
| TDEE | Harris-Benedict equation + activity multiplier |
| Calorie target | Goal-based adjustment (−500 / 0 / +400 kcal) |
| Macro split | Goal-specific carbs/protein/fat ratios |
| Meal plan | 7-day unique daily plans from 65+ food items |
| Diet filter | Veg / Non-Veg / Vegan preference |
| Allergy filter | Gluten, Dairy, Egg, Nuts, Peanuts, Fish |
| UI | Animated macro rings, meal cards, weekly table |

---

## Inputs

- Age, Gender, Weight, Height
- Activity level (Low / Medium / High)
- Goal (Weight Loss / Maintenance / Weight Gain)
- Dietary preference (Veg / Non-Veg / Vegan)
- Allergies (optional checkboxes)
- Available food items (optional text input)

## Outputs

- BMI & category
- TDEE & daily calorie target
- Breakfast / Lunch / Dinner / Snack for today
- Macro breakdown with animated SVG rings
- Full 7-day weekly meal table
- Weekly nutritional averages
