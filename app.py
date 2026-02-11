from flask import Flask, render_template, request
import json
import os

app = Flask(__name__)

# BMI calculate function
def calculate_bmi(height, weight):
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    return round(bmi, 2)
# read current day
def get_day():
    if not os.path.exists("progress.json"):
        return 1
    with open("progress.json","r") as f:
        data = json.load(f)
        return data["day"]

# update day
def next_day():
    day = get_day() + 1
    if day > 30:
        day = 30
    with open("progress.json","w") as f:
        json.dump({"day":day},f)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Result page
@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    height = float(request.form["height"])
    weight = float(request.form["weight"])

    bmi = calculate_bmi(height, weight)

    if bmi < 18.5:
        status = "Underweight"
        workout = [
            "Pushups (3 x 8-10)",
            "Squats (3 x 12-15)",
            "Pullups practice",
            "Dumbbell Curl"
        ]
        diet = "Banana + Peanut butter + Milk, 4 meals per day"

    elif bmi < 25:
        status = "Normal weight"
        workout = [
            "Bench Press",
            "Barbell Squats",
            "Shoulder Press",
            "Light Cardio"
        ]
        diet = "Chapati, Rice, Eggs, Balanced diet"

    else:
        status = "Overweight"
        workout = [
            "Walking 20 mins",
            "Jumping Jacks",
            "High Knees",
            "Pushups & Squats"
        ]
        diet = "Low oil food, more vegetables"

    return render_template("result.html",
                           name=name,
                           bmi=bmi,
                           status=status,
                           workout=workout,
                           diet=diet)
@app.route("/complete")
def complete():
    next_day()
    return """
    <h2 style='font-family:Arial;text-align:center;margin-top:80px'>
    ✅ Workout Saved Successfully! <br><br>
    Tomorrow Day unlocked 💪
    <br><br>
    <a href="/">Go Back Home</a>
    </h2>
    """
if __name__ == "__main__":
    app.run()
