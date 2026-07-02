from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file.")

llm = ChatGroq(
    model="qwen/qwen3-32b",
    temperature=0,
    api_key=GROQ_API_KEY
)

import re


def clean_response(text: str) -> str:
    """
    Remove the reasoning section from Qwen responses.
    """

    return re.sub(
        r"<think>.*?</think>",
        "",
        text,
        flags=re.DOTALL
    ).strip()

def build_prompt(attack_name, confidence, top_features):
    """
    Build the prompt for the LLM using prediction results.
    """

    feature_text = ""

    for _, row in top_features.iterrows():
        feature_text += (
            f"- {row['Feature']}: {row['Readable Value']} "
            f"(Importance: {row['SHAP Value']:.3f})\n"
        )

    return f"""
You are an expert Cybersecurity Analyst specializing in Network Root Cause Analysis.

Analyze the following prediction.

Predicted Attack:
{attack_name}

Prediction Confidence:
{confidence:.2f}%

Top Contributing Features:
{feature_text}

Generate a professional cybersecurity report with the following sections:

1. Attack Summary
2. Root Cause Analysis
3. Why These Features Contributed
4. Confidence Assessment
5. Risk Assessment
6. Recommended Mitigation Steps
7. Prevention Measures

Write professionally using Markdown headings.
Do not reveal your reasoning process.
Do not include <think> tags.
"""

def generate_ai_report(attack_name, confidence, top_features):
    """
    Generate a cybersecurity analysis report using the LLM.
    """

    prompt = build_prompt(
        attack_name,
        confidence,
        top_features
    )

    response = llm.invoke(prompt)

    report = clean_response(response.content)

    return report