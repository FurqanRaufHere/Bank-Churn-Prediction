from fastapi import FastAPI
from pydantic import BaseModel
from app.model import predict_churn

# Initialize FastAPI app
app = FastAPI(
    title="Bank Churn Prediction API",
    description="Predicts whether a bank customer will churn or not.",
    version="1.0.0"
)

# Define the input schema
class CustomerFeatures(BaseModel):
    CreditScore: int
    Geography: str
    Gender: str
    Age: int
    Tenure: int
    Balance: float
    NumOfProducts: int
    HasCrCard: int
    IsActiveMember: int
    EstimatedSalary: float

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to the Bank Churn Prediction API!"}

# Prediction endpoint
@app.post("/predict")
def predict(data: CustomerFeatures):
    # Convert pydantic model to dict
    features = {
        "CreditScore": data.CreditScore,
        "Geography": data.Geography,
        "Gender": data.Gender,
        "Age": data.Age,
        "Tenure": data.Tenure,
        "Balance": data.Balance,
        "Num Of Products": data.NumOfProducts,
        "Has Credit Card": data.HasCrCard,
        "Is Active Member": data.IsActiveMember,
        "Estimated Salary": data.EstimatedSalary
    }

    result = predict_churn(features)

    return {
        "churn": result["churn"],
        "churn_probability": f"{result['probability']}%",
        "result": "Yes ⚠️" if result["churn"] == 1 else "No ✅"
    }