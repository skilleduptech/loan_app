from flask import Flask, render_template, request
import pickle
import pandas as pd
import os
from explain import generate_eligibility_explanation

app = Flask(__name__)

# ---------- Load model safely ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "model_pipeline.pkl")

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

# ---------- Routes ----------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    form_data = {
        "age": int(request.form["age"]),
        "occupation_status": request.form["occupation_status"],
        "years_employed": float(request.form["years_employed"]),
        "annual_income": float(request.form["annual_income"]),
        "credit_score": float(request.form["credit_score"]),
        "credit_history_years": float(request.form["credit_history_years"]),
        "savings_assets": float(request.form["savings_assets"]),
        "current_debt": float(request.form["current_debt"]),
        "defaults_on_file": int(request.form["defaults_on_file"]),
        "delinquencies_last_2yrs": int(request.form["delinquencies_last_2yrs"]),
        "derogatory_marks": int(request.form["derogatory_marks"]),
        "product_type": request.form["product_type"],
        "loan_intent": request.form["loan_intent"],
        "loan_amount": float(request.form["loan_amount"]),
        "interest_rate": float(request.form["interest_rate"]),
        "debt_to_income_ratio": float(request.form["debt_to_income_ratio"]),
        "loan_to_income_ratio": float(request.form["loan_to_income_ratio"]),
        "payment_to_income_ratio": float(request.form["payment_to_income_ratio"])
    }

    df = pd.DataFrame([form_data])

    prediction = model.predict(df)[0]

    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(df)[0][1]
    else:
        proba = 0.0

    explanation = generate_eligibility_explanation(form_data, prediction)

    return render_template(
        "result.html",
        data=form_data,
        eligibility=explanation["decision"],
        probability=round(proba * 100, 2),
        reasons=explanation["reasons"]
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
