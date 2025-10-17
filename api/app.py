from flask import Flask, request, jsonify
import joblib
import pandas as pd
import json

# -----------------------------------------------------------
# Load model and schema
# -----------------------------------------------------------
model = joblib.load("../models/car_price_model.joblib")
with open("../models/schema.json") as f:
    schema = json.load(f)

app = Flask(__name__)

# -----------------------------------------------------------
# Prediction endpoint
# -----------------------------------------------------------


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    df = pd.DataFrame([data])

    # --- Feature engineering ---
    # Compute car_age from year (if provided)
    if "year" in df.columns:
        df["car_age"] = schema["reference_year_for_age"] - df["year"]
        df = df.drop(columns=["year"])

    # --- Prepare a row with all expected columns ---
    row = {col: 0 for col in schema["expected_columns"]}

    # Numeric features
    for num_col in ["km_driven", "car_age"]:
        if num_col in df.columns and num_col in row:
            row[num_col] = float(df.iloc[0][num_col])

    # --- Map categoricals to one-hot columns ---
    mappings = {
        "fuel": "fuel_{}",
        "seller_type": "seller_type_{}",
        "transmission": "transmission_{}",
        "owner": "owner_{}",
    }

    for raw_col, pattern in mappings.items():
        if raw_col in df.columns:
            val = str(df.iloc[0][raw_col])
            dummy_name = pattern.format(val)
            if dummy_name in row:
                row[dummy_name] = 1  # set that category to 1

    # --- Convert to DataFrame with correct column order ---
    X_input = pd.DataFrame([row], columns=schema["expected_columns"])

    # --- Make prediction ---
    prediction = model.predict(X_input)[0]

    return jsonify({"predicted_price_lakh": round(prediction, 2)})


# -----------------------------------------------------------
# Run the Flask app
# -----------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
