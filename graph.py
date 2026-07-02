from langgraph.graph import StateGraph, START, END

from state import AnalysisState

from nodes import (
    predict_node,
    shap_node,
    feature_node,
    report_node,
)
workflow = StateGraph(AnalysisState)
workflow.add_node("predict", predict_node)

workflow.add_node("shap", shap_node)

workflow.add_node("features", feature_node)

workflow.add_node("report", report_node)
workflow.add_edge(START, "predict")

workflow.add_edge("predict", "shap")

workflow.add_edge("shap", "features")

workflow.add_edge("features", "report")

workflow.add_edge("report", END)
graph = workflow.compile()