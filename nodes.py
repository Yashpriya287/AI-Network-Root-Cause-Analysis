from state import AnalysisState

from utils import (
    xgb_model,
    target_encoder,
    generate_shap,
    extract_top_features
)

from llm import generate_ai_report

import pandas as pd

def predict_node(state: AnalysisState):
    """
    Predict attack type and confidence.
    """

    sample = pd.read_csv("models/demo_samples.csv").iloc[
        [state["sample_index"]]
    ]

    pred_class = int(
        xgb_model.predict(sample)[0]
    )

    confidence = float(
        xgb_model.predict_proba(sample).max() * 100
    )

    attack_name = target_encoder.inverse_transform(
        [pred_class]
    )[0]

    return {
        "sample": sample,
        "pred_class": pred_class,
        "attack_name": attack_name,
        "confidence": confidence
    }

def shap_node(state: AnalysisState):
    """
    Generate SHAP explanation for the predicted sample.
    """

    explanation = generate_shap(
        state["sample"]
    )

    return {
        "explanation": explanation
    }

def feature_node(state: AnalysisState):
    """
    Extract the most important SHAP features.
    """

    top_features = extract_top_features(
        sample=state["sample"],
        explanation=state["explanation"],
        pred_class=state["pred_class"],
        top_n=5
    )

    return {
        "top_features": top_features
    }

def report_node(state: AnalysisState):
    """
    Generate the AI cybersecurity report.
    """

    report = generate_ai_report(
        attack_name=state["attack_name"],
        confidence=state["confidence"],
        top_features=state["top_features"]
    )

    return {
        "report": report
    }