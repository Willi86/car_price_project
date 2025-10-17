🚗 Car Price Prediction Project

📘 Overview
This project demonstrates a full machine learning workflow — from data to a working web API — as part of the Examinerande Uppgift: Maskininlärningsprojekt från Data till Web-API.
The model predicts the selling price of a used car based on details like mileage, year, fuel type, and transmission.

──────────────────────────────
🧩 Project Structure
car_price_project/
├─ data/
│ └─ car_data.csv
├─ notebooks/
│ └─ 01_EDA_and_Model.ipynb
├─ models/
│ ├─ car_price_model.joblib
│ └─ schema.json
├─ api/
│ └─ app.py
├─ requirements.txt
└─ README.txt

──────────────────────────────
🧠 Phases

Fas 1 – Datainsamling & Urval
• Dataset: CarDekho Used Car Data (Kaggle)
• Task: Predict the selling price of a used car.
• Target variable: selling_price
• Features: year, km_driven, fuel, seller_type, transmission, owner

Fas 2 – Explorativ Dataanalys (EDA)
• Visualized distributions and relationships.
• Checked for missing values (none found).
• Patterns discovered:

- Newer cars → higher prices.
- More kilometers → lower prices.
- Diesel cars → slightly higher prices.

Fas 3 – Modellträning & Utvärdering
Model Comparison:
Linear Regression: R² = 0.40, RMSE = 426,787, MAE = 221,706
Random Forest: R² = 0.50, RMSE = 391,792, MAE = 169,692

Chosen model: RandomForestRegressor

Fas 4 – API-utveckling
• Flask REST API (api/app.py)
• Endpoint: POST /predict
• Example input:
{
"year": 2017,
"km_driven": 42000,
"fuel": "Petrol",
"seller_type": "Dealer",
"transmission": "Manual",
"owner": "First Owner"
}
• Example output:
{"predicted_price_lakh": 798022.21}

──────────────────────────────
🧪 How to Run Locally

1. Clone this repo
2. Install dependencies
   pip install -r requirements.txt
3. Run the API
   cd api
   python app.py
4. Test with Postman
   URL: http://127.0.0.1:5000/predict
   Method: POST
   Body → Raw → JSON

──────────────────────────────
📈 Notes
• Date: October 2025
• Course: Maskininlärning – Examinerande Uppgift
