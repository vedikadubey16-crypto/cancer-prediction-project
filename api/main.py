
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import joblib
import os

app = FastAPI(
    title="Cancer Cell Prediction API",
    description="Machine Learning Cancer Classification API",
    version="1.0"
)

# ---------------- LOAD MODEL ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "..",
    "models",
    "final_model.pkl"
)

model = joblib.load(MODEL_PATH)


# ---------------- SELECTED FEATURES ----------------

FEATURES = [
    "worst texture",
    "worst radius",
    "worst concave points",
    "worst area",
    "worst perimeter",
    "radius error",
    "mean texture",
    "mean concave points",
    "area error",
    "worst symmetry",
    "mean area",
    "worst smoothness",
    "mean radius"
]

# Check model input dimensions
if hasattr(model, "n_features_in_"):
    if model.n_features_in_ != len(FEATURES):
        raise RuntimeError(
            "Model must be retrained using exactly 13 selected features."
        )


# ---------------- REQUEST SCHEMA ----------------

class PredictionInput(BaseModel):
    data: dict[str, float]


# ---------------- HOME ROUTE ----------------

@app.get("/")
def home():

    return {
        "message": "Cancer Cell Prediction API is running"
    }


# ---------------- PREDICTION ROUTE ----------------

@app.post("/predict")
def predict(input_data: PredictionInput):

    try:

        data = input_data.data

        missing_features = [
            feature for feature in FEATURES
            if feature not in data
        ]

        if missing_features:
            raise HTTPException(
                status_code=400,
                detail=f"Missing features: {missing_features}"
            )

        if len(data) != len(FEATURES):
            raise HTTPException(
                status_code=400,
                detail="Exactly 13 features are required."
            )

        # Preserve training feature order
        input_df = pd.DataFrame(
            [[data[feature] for feature in FEATURES]],
            columns=FEATURES
        )

        # Model prediction
        prediction = int(model.predict(input_df)[0])

        # Probability of positive class (1 = malignant)
        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(input_df)[0]

            classes = list(model.classes_)

            if 1 not in classes:
                raise ValueError(
                    "Model does not contain positive class 1."
                )

            cancer_probability = float(
                probabilities[classes.index(1)]
            )

        else:
            raise ValueError(
                "Loaded model does not support predict_proba."
            )

        result = (
            "Malignant" if prediction == 1 else "Benign"
        )

        return {
            "result": result,
            "prediction": prediction,
            "cancer_probability": cancer_probability
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
