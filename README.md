# 🏦 Bank Churn Prediction App

A full-stack Machine Learning application that predicts whether a bank customer is likely to churn. Built with a **FastAPI** backend serving a trained **Random Forest** model and a **Streamlit** frontend for interactive predictions.

---

## 📌 Project Overview

| Item | Details |
|------|---------|
| **Task** | Binary Classification |
| **Target** | `Churn` -> `1` if customer churned, `0` otherwise |
| **Model** | Random Forest Classifier |
| **Accuracy** | 86.35% |
| **ROC-AUC** | 0.8544 |
| **Dataset** | Bank Churn Modelling (10,000 records) |

---

## 📁 Project Structure

```
bank_churn_app/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # FastAPI routes
│   │   └── model.py         # Model loading & prediction logic
│   ├── model.pkl            # Trained Random Forest model
│   └── requirements.txt
├── frontend/
│   ├── app.py               # Streamlit UI
│   └── requirements.txt
└── README.md
```

---

## ⚙️ How to Run

### Prerequisites
- Python 3.10+
- `model.pkl` placed inside `backend/`

---

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/bank-churn-app.git
cd bank_churn_app
```

---

### 2. Run the Backend (FastAPI)

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend will be live at: `http://127.0.0.1:8000`
Swagger docs available at: `http://127.0.0.1:8000/docs`

---

### 3. Run the Frontend (Streamlit)

Open a **new terminal** (keep backend running):

```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

Frontend will open at: `http://localhost:8501`

---

## 🔁 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Welcome message |
| `POST` | `/predict` | Returns churn prediction |

### Request Body (`/predict`)

```json
{
  "CreditScore": 650,
  "Geography": "France",
  "Gender": "Male",
  "Age": 40,
  "Tenure": 5,
  "Balance": 50000.0,
  "NumOfProducts": 2,
  "HasCrCard": 1,
  "IsActiveMember": 0,
  "EstimatedSalary": 60000.0
}
```

## 🤖 Model Performance

```
Accuracy:       86.35%
ROC-AUC Score:  0.8544

Classification Report:
              precision    recall  f1-score
Not Churned      0.88      0.96      0.92
Churned          0.77      0.47      0.58
```

---

## 🛠️ Assumptions & Preprocessing

- Columns `CustomerId` and `Surname` were dropped as they carry no predictive value.
- Categorical features `Geography` and `Gender` were encoded using **OneHotEncoding** with `drop="first"` to avoid multicollinearity.
- All numerical features were passed through as-is — no scaling was applied since Random Forest is not distance-based and does not require it.
- The dataset column names contain spaces (e.g., `Num Of Products`, `Has Credit Card`) — these are preserved internally in the pipeline and mapped correctly from the API input.
- A **scikit-learn Pipeline** was used to bundle preprocessing and the classifier together, ensuring the same transformations are applied consistently during both training and inference.
- Train/test split: **80/20** with `stratify=y` to maintain class balance.

---

## 📦 Dependencies

**Backend:**
```
fastapi==0.135.2
uvicorn==0.42.0
scikit-learn==1.6.1
pandas==3.0.2
numpy==2.4.4
pydantic==2.12.5
```

**Frontend:**
```
streamlit==1.56.0
requests==2.33.1
```