import joblib
import shap
from pathlib import Path
import numpy as np
import pandas as pd

# -----------------------------
# Project Paths
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"

# -----------------------------
# Load Saved Artifacts
# -----------------------------

xgb_model = joblib.load(MODEL_DIR / "xgb_model.pkl")

encoder = joblib.load(MODEL_DIR / "ordinal_encoder.pkl")

target_encoder = joblib.load(MODEL_DIR / "target_encoder.pkl")

feature_names = joblib.load(MODEL_DIR / "feature_names.pkl")

# -----------------------------
# SHAP Explainer
# -----------------------------

explainer = shap.TreeExplainer(xgb_model)

def decode_feature(feature_name, value):

    if feature_name == "proto":
        return encoder.categories_[0][int(value)]

    elif feature_name == "service":
        return encoder.categories_[1][int(value)]

    elif feature_name == "state":
        return encoder.categories_[2][int(value)]

    return value

def generate_shap(sample):
    """
    Generate SHAP explanation for a single network flow.
    """

    explanation = explainer(sample)

    return explanation

def extract_top_features(sample, explanation, pred_class, top_n=5):
    """
    Extract the top SHAP features for a prediction.
    """

    # SHAP values for predicted class
    shap_values = explanation.values[0, :, pred_class]

    # Feature values
    feature_values = sample.iloc[0].values

    # Feature names
    feature_names = sample.columns

    # Top feature indices
    top_idx = np.argsort(np.abs(shap_values))[::-1][:top_n]

    # Create dataframe
    result = pd.DataFrame({
        "Feature": feature_names[top_idx],
        "Value": feature_values[top_idx],
        "SHAP Value": shap_values[top_idx]
    })

    # Decode categorical values
    result["Readable Value"] = result.apply(
        lambda row: decode_feature(row["Feature"], row["Value"]),
        axis=1
    )

    return result