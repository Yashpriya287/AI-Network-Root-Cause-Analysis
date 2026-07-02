# 🛡️ AI Network Root Cause Analysis

An AI-powered cybersecurity application that analyzes network traffic samples, predicts potential network attacks using a trained XGBoost model, explains the prediction using SHAP Explainability, and generates a professional root cause analysis report using a Large Language Model (Groq LLM) orchestrated through LangGraph.

---

## 📌 Problem Statement

Modern networks generate massive amounts of traffic, making it difficult for security analysts to manually investigate suspicious activities. Traditional machine learning models can predict attacks, but they often fail to explain **why** a prediction was made.

This project bridges that gap by combining:

- Machine Learning for attack prediction
- SHAP Explainability for model interpretation
- Large Language Models for human-readable cybersecurity reports
- LangGraph workflow orchestration

to provide an end-to-end explainable cybersecurity analysis pipeline.

---

## 🚀 Features

- Detects network attacks using a trained XGBoost model
- Generates confidence score for each prediction
- Explains predictions using SHAP values
- Displays top contributing network features
- Generates an AI-powered cybersecurity report
- Professional Streamlit interface
- Downloadable analysis report

---

## 🏗️ Project Architecture

```
Network Sample
        │
        ▼
Prediction Node (XGBoost)
        │
        ▼
Explainability Node (SHAP)
        │
        ▼
LLM Report Generation (Groq)
        │
        ▼
Professional Cybersecurity Report
```

---

## 🛠️ Tech Stack

- Python
- Streamlit
- XGBoost
- SHAP
- LangGraph
- LangChain
- Groq LLM
- Pandas
- Scikit-Learn
- Joblib

---

## 📂 Project Structure

```
AI-Network-Root-Cause-Analysis
│
├── app.py                 # Streamlit UI
├── graph.py               # LangGraph workflow
├── nodes.py               # Workflow nodes
├── state.py               # Shared workflow state
├── utils.py               # Model loading & SHAP utilities
├── llm.py                 # Groq LLM integration
├── models/                # Trained model & encoders
├── screenshots/           # Application screenshots
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📸 Application Preview

### Home Screen

![Home](screenshots/home.png)

---

### Prediction Results

![Prediction](screenshots/prediction.png)

---

### AI Cybersecurity Report

![Report](screenshots/report.png)

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Yashpriya287/AI-Network-Root-Cause-Analysis.git
```

Move into the project

```bash
cd AI-Network-Root-Cause-Analysis
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```
GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```

---

## 🔄 Workflow

1. Select a network traffic sample.
2. XGBoost predicts the attack category.
3. SHAP identifies the most influential features.
4. LangGraph orchestrates the workflow.
5. Groq LLM generates a detailed cybersecurity report.
6. The report is displayed and can be downloaded.

---

## 📊 Dataset

This project uses a network intrusion detection dataset containing various network traffic features such as:

- Protocol Type
- Service
- State
- Source Bytes
- Destination Bytes
- Packet Size
- TTL
- Connection Duration
- Network Statistics

The trained model classifies different categories of malicious network activities and generates explanations for each prediction.

---

## 🔮 Future Improvements

- Upload custom network traffic files
- Real-time packet analysis
- Interactive SHAP visualizations
- Attack trend dashboard
- PDF report generation
- Multi-model ensemble prediction

---

## 👨‍💻 Author

**Yashpriya Dwivedi**

GitHub: https://github.com/Yashpriya287

---

## ⭐ If you found this project helpful, consider giving it a star!
