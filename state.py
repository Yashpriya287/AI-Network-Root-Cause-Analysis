from typing import TypedDict

import pandas as pd
import shap


class AnalysisState(TypedDict):
    """
    Shared state for the Network Root Cause Analysis workflow.
    """

    # Input
    sample_index: int
    sample: pd.DataFrame

    # Prediction
    pred_class: int
    attack_name: str
    confidence: float

    # Explainability
    explanation: shap.Explanation
    top_features: pd.DataFrame

    # LLM Output
    report: str