from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load the trained model
model = pickle.load(open("HDI.pkl", "rb"))

# Home Page
@app.route("/")
def home():
    return render_template("home.html")

# Prediction Page
@app.route("/predictpage")
def predictpage():
    return render_template("index.html")

# Prediction
@app.route("/predict", methods=["POST"])
def predict():

    life = float(request.form["life"])
    expected = float(request.form["expected"])
    mean = float(request.form["mean"])
    income = float(request.form["income"])

    sample = pd.DataFrame({
        "Life Expectancy at Birth (2021)": [life],
        "Expected Years of Schooling (2021)": [expected],
        "Mean Years of Schooling (2021)": [mean],
        "Gross National Income Per Capita (2021)": [income]
    })

    prediction = model.predict(sample)
    score = round(prediction[0], 3)

    # Optional: classify the score
    if score < 0.55:
        category = "Low HDI"
    elif score < 0.70:
        category = "Medium HDI"
    elif score < 0.80:
        category = "High HDI"
    else:
        category = "Very High HDI"

    result = f"Predicted HDI Score: {score} ({category})"

    return render_template("result.html", prediction_text=result)

if __name__ == "__main__":
    app.run(debug=True)