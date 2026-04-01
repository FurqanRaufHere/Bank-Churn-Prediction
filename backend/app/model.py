import pickle
import pandas as pd

# Load the trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

def predict_churn(features: dict) -> dict:
    """
    Accepts a dictionary of feature values,
    returns prediction (0/1) and churn probability.
    """
    # Convert input dict to DataFrame
    df = pd.DataFrame([features])

    # Get prediction and probability
    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]

    return {
        "churn": int(prediction),
        "probability": round(float(probability) * 100, 2)
    }