# BizMind AI

**BizMind AI** is an AI-powered Business Intelligence Assistant that helps businesses analyze their data, generate insights, answer natural language queries, and support data-driven decision-making using Machine Learning and Natural Language Processing (NLP).

## Features

* Upload and analyze business datasets (CSV, Excel)
* Generate business insights and analytics
* Natural language querying of business data
* Sales and performance forecasting using Machine Learning
* Interactive dashboards and visualizations
* Automated business recommendations
* Data-driven decision support

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* FastAPI
* Uvicorn

### Data Processing

* Pandas
* NumPy

### Machine Learning

* Scikit-learn

### Natural Language Processing (NLP)

* NLTK
* spaCy

### Data Visualization

* Plotly
* Matplotlib

### File Processing

* OpenPyXL

---

## Project Structure

```text
BizMindAi/
│
├── backend/
│   ├── api/
│   ├── services/
│   ├── ml/
│   ├── nlp/
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── data/
│   └── uploads/
│
├── reports/
│
├── requirements.txt
│
└── README.md
```

---

## Installation

### Create Virtual Environment

```bash
python3 -m venv .venv
```

### Activate Virtual Environment

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run FastAPI Backend

```bash
uvicorn backend.main:app --reload
```

Backend will be available at:

```text
http://127.0.0.1:8000
```

---

## Run Streamlit Frontend

```bash
streamlit run frontend/app.py
```

Frontend will be available at:

```text
http://localhost:8501
```

---

## Future Enhancements

* Advanced forecasting models
* Voice-based querying
* Real-time dashboards
* Multi-dataset analysis
* AI-generated business reports
* Cloud deployment
* Role-based access control

---

## Project Objective

The primary objective of BizMind AI is to provide an intelligent business assistant capable of analyzing organizational data, understanding user queries through Natural Language Processing, and generating actionable insights using Machine Learning techniques.
