"""
explain.py
-----------
Business rules to explain loan eligibility decisions
"""

def generate_eligibility_explanation(input_data: dict, prediction: int) -> dict:
    """
    Generate human-readable eligibility reasons

    Parameters
    ----------
    input_data : dict
        User input features
    prediction : int
        Model prediction (1 = Eligible, 0 = Not Eligible)

    Returns
    -------
    dict
        explanation summary
    """

    reasons = []
    strengths = []

    # Extract features with defaults
    age = input_data.get("age", 0)
    occupation_status = input_data.get("occupation_status", "")
    years_employed = input_data.get("years_employed", 0)
    annual_income = input_data.get("annual_income", 0)
    credit_score = input_data.get("credit_score", 0)
    credit_history_years = input_data.get("credit_history_years", 0)
    savings_assets = input_data.get("savings_assets", 0)
    current_debt = input_data.get("current_debt", 0)
    defaults_on_file = input_data.get("defaults_on_file", 0)
    delinquencies_last_2yrs = input_data.get("delinquencies_last_2yrs", 0)
    derogatory_marks = input_data.get("derogatory_marks", 0)
    product_type = input_data.get("product_type", "")
    loan_intent = input_data.get("loan_intent", "")
    loan_amount = input_data.get("loan_amount", 0)
    interest_rate = input_data.get("interest_rate", 0)
    debt_to_income_ratio = input_data.get("debt_to_income_ratio", 0)
    loan_to_income_ratio = input_data.get("loan_to_income_ratio", 0)
    payment_to_income_ratio = input_data.get("payment_to_income_ratio", 0)

    # Business Rules
    if credit_score < 650:
        reasons.append("Credit score is below the minimum threshold (650).")
    else:
        strengths.append("Strong credit score.")

    if annual_income < 25000:
        reasons.append("Annual income is below the recommended minimum (25,000).")
    else:
        strengths.append("Sufficient annual income.")

    if loan_amount > annual_income * 5:
        reasons.append("Requested loan amount is too high compared to income.")
    else:
        strengths.append("Loan amount is within acceptable range.")

    if years_employed < 1:
        reasons.append("Employment history is too short.")
    else:
        strengths.append("Stable employment history.")

    if defaults_on_file > 0:
        reasons.append(f"There are {defaults_on_file} defaults on file.")
    else:
        strengths.append("No defaults on file.")

    if delinquencies_last_2yrs > 0:
        reasons.append(f"There are {delinquencies_last_2yrs} delinquencies in the last 2 years.")
    else:
        strengths.append("No recent delinquencies.")

    if derogatory_marks > 0:
        reasons.append(f"Derogatory marks present: {derogatory_marks}.")
    else:
        strengths.append("No derogatory marks.")

    if debt_to_income_ratio > 0.4:
        reasons.append(f"Debt-to-income ratio ({debt_to_income_ratio:.2f}) is higher than recommended.")
    else:
        strengths.append("Healthy debt-to-income ratio.")

    if payment_to_income_ratio > 0.3:
        reasons.append(f"Payment-to-income ratio ({payment_to_income_ratio:.2f}) is high.")
    else:
        strengths.append("Payment-to-income ratio is within safe limits.")

    if age < 18 or age > 70:
        reasons.append("Applicant age is outside the preferred range (18-70).")
    else:
        strengths.append("Age is within preferred range.")

    # Final Message
    if prediction == 1:
        decision_message = "You meet our eligibility criteria."
    else:
        decision_message = "You do not meet our current eligibility criteria."

    return {
        "decision": "Eligible" if prediction == 1 else "Not Eligible",
        "decision_message": decision_message,
        "reasons": reasons,
        "strengths": strengths
    }
