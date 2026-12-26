<div align="center">

<img src="ui/assets/logo.jpg" width="100" alt="NovaReality Logo"/>

# NovaReality
### The Ultra-Premium AI Feasibility & Model Reality Suite

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.61-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.141-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Altair](https://img.shields.io/badge/Altair-6.x%20(Vega--Lite%20v6)-4C78A8?logo=vega&logoColor=white)](https://altair-viz.github.io/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9-F7931E?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Evaluate ML project viability — before you write a single line of model code.**

</div>

---

## What is NovaReality?

NovaReality is an end-to-end **AI Feasibility & Readiness Assessment Suite** that helps data scientists, ML engineers, and product teams answer the most important question before any model build:

> *"Is this ML project actually worth building — and will it succeed?"*

Instead of blindly jumping into model training, NovaReality walks you through a **structured 5-step pipeline** — from business problem analysis all the way to a downloadable executive PDF report — so teams can make informed, data-backed decisions before committing engineering resources.

---

## Key Features

| Feature | Description |
|---|---|
| 🧠 **Business Intelligence Engine** | NLP-based feasibility scoring for any business problem statement across 9+ domains (Healthcare, Manufacturing, Banking, HR, Logistics, SaaS, Retail, Real Estate, EdTech) |
| 📊 **Data Health & Risk Engine** | Automated dataset quality auditing — missing values, duplicates, bias detection, schema analysis |
| 🔮 **Signal-to-Noise Reality Estimator** | Compares Baseline, Linear, and Random Forest model performance to determine if ML will genuinely outperform simple rules |
| 📄 **Executive PDF Report** | Auto-generated 4-section report with transparent 3-component scoring formula, score breakdown, and specific action items |
| ⚡ **Synthetic Dataset Generator** | Produces logically consistent synthetic datasets (Real Estate & Customer Churn) with correct city→region mappings and age/segment constraints |

---

## Screenshots

| Step 1 — Business Intelligence | Step 2 — Data Quality Engine |
|:---:|:---:|
| ![Step 1](screenshots/step1_business_intelligence.png) | ![Step 2](screenshots/step2_data_quality.png) |

| Step 3 — Model Reality Check | Step 4 — Final Report |
|:---:|:---:|
| ![Step 3](screenshots/step3_model_reality.png) | ![Step 4](screenshots/step4_final_report.png) |

<div align="center">

**Step 5 — Synthetic Dataset Generator**

![Step 5](screenshots/step5_dataset_generator.png)

</div>

---

## 5-Step Pipeline

```
Step 1 ──► Step 2 ──► Step 3 ──► Step 4 ──► Step 5
  │            │           │           │           │
Business    Data       Model       Final       Synthetic
 Problem    Quality    Reality    Report       Dataset
Feasibility  Audit     Check    (PDF/Score)  Generator
```

### Step 1 — Business Intelligence
- Paste any business problem statement in plain English
- Supports **9 ML domains** out of the box: Healthcare, Manufacturing, HR & Talent, Logistics & Supply Chain, Retail & Inventory, Banking & Credit, SaaS & Subscriptions, Real Estate, Education & EdTech
- Returns: Problem Type, Feasibility Score (0–100), Score Breakdown, Suggested Target Variable, Primary Evaluation Metric, Clarifying Questions

### Step 2 — Data Quality Engine
- Upload any CSV or Excel file (up to 200MB)
- Detects: total missing cells %, per-column missingness, exact duplicate rows, sensitive/bias columns (gender, race, age, income, etc.)
- Renders an interactive Altair column distribution histogram

### Step 3 — Model Reality Check
- Auto-detects appropriate target column and Problem Type (Classification/Regression) from data
- Trains 3 models: Dummy Baseline, Logistic/Linear Regression, Random Forest
- Returns Signal Strength (Strong / Moderate / Weak) with a comparative bar chart

### Step 4 — Executive Readiness Report
- Computes **Overall NovaReality Index** using transparent 3-component weighted formula:
  ```
  Index = (Business Feasibility × 35%) + (Data Quality × 35%) + (Model Reality Signal × 30%)
  ```
- Lists specific, named action items (e.g. exact columns to clean, duplicate count to remove)
- Downloads as a formatted **PDF report**

### Step 5 — Synthetic Dataset Generator
- Generates production-quality synthetic datasets (100–5,000 rows)
  - **Real Estate Pricing** (14-column regression dataset with Mumbai, Gurgaon, Bangalore pricing)
  - **Customer Churn Simulation** (65-column classification dataset with 9 feature categories)
- Enforces logical consistency (Student → Age 18–24, Bangalore → South region)

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Frontend UI** | Streamlit 1.61 |
| **Backend API** | FastAPI 0.141 + Uvicorn |
| **Data Processing** | Pandas 3.x + NumPy 2.x |
| **Machine Learning** | scikit-learn 1.9 (Logistic/Linear Regression, Random Forest, Dummy Classifiers) |
| **Explainability** | SHAP 0.52 |
| **Charting** | Altair 6.x (Vega-Lite v6) |
| **PDF Generation** | fpdf2 2.8 |
| **Data Validation** | Pydantic v2 |
| **Image Processing** | Pillow 12 |

---

## Project Structure

```
NovaReality/
├── app/
│   ├── api/
│   │   └── router.py               # FastAPI route definitions
│   ├── core/
│   │   ├── business_intelligence.py # NLP domain analysis engine
│   │   ├── data_risk_engine.py      # Dataset health & bias auditor
│   │   ├── reality_estimator.py     # Baseline vs complex model comparator
│   │   ├── report_generator.py      # PDF executive report builder
│   │   ├── data_generator.py        # Synthetic dataset generator
│   │   ├── auto_ml.py               # AutoML pipeline utilities
│   │   ├── explainer.py             # SHAP-based model explainer
│   │   └── deployment.py            # Deployment readiness checker
│   └── models/
│       └── schemas.py               # Pydantic data models
├── ui/
│   ├── assets/
│   │   ├── logo.jpg                 # NovaReality brand logo
│   │   ├── logo_sm.png              # Small sidebar logo
│   │   └── favicon.png              # Browser tab favicon
│   └── main.py                      # Streamlit frontend (all 5 steps)
├── .streamlit/
│   └── config.toml                  # Theme & toolbar configuration
├── main.py                          # FastAPI app entry point
├── requirements.txt                 # Pinned Python dependencies
├── start.bat                        # One-click Windows launcher
└── README.md                        # This file
```

---

## Installation & Setup

### Prerequisites
- **Python 3.12+** — [Download](https://www.python.org/downloads/)
- **pip** (comes with Python)
- Windows / macOS / Linux

### Quick Start (Windows)

1. **Clone the repository**
   ```bash
   git clone https://github.com/ialtaf14/NovaReality.git
   cd NovaReality
   ```

2. **Double-click `start.bat`** — it will automatically:
   - Create a virtual environment (if not already present)
   - Install all dependencies from `requirements.txt`
   - Launch the Streamlit app at `http://localhost:8501`

### Manual Setup

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the Streamlit UI
streamlit run ui/main.py

# 5. (Optional) Launch the FastAPI backend separately
uvicorn main:app --reload --port 8000
```

### Verify Installation
```bash
python -c "import streamlit, altair, sklearn, fpdf; print('All dependencies OK')"
```

---

## Usage Guide

### 1. Evaluate a Business Problem (Step 1)
```
Enter: "Predict which hospital patients are at risk of 30-day readmission 
        based on age, diagnosis codes, length of stay, and lab results."

Output:
  - Problem Type: Classification
  - Feasibility Score: 95/100
  - Suggested Target: 30Day_Hospital_Readmission_Flag (0/1)
  - Primary Metric: ROC-AUC & Sensitivity (Recall @ 90%)
  - Score Breakdown: Base +50, Action Verb +20, Feature Spec +15, Target +10
```

### 2. Audit Your Dataset (Step 2)
```
Upload: any_dataset.csv

Output:
  - Health Score, Risk Level
  - Missing cells %, per-column breakdown
  - Duplicate row count
  - Sensitive column flags
  - Interactive distribution chart
```

### 3. Run Reality Check (Step 3)
```
Select: Target column (auto-excludes ID columns)
Select: Problem Type (auto-detected from data)

Output:
  - Signal Strength: Strong / Moderate / Weak
  - Baseline vs Linear vs Random Forest performance chart
  - Strategic recommendation
```

---

## Scoring Formula

The **Overall NovaReality Index** is calculated transparently as:

$$\text{Index} = (B \times 0.35) + (D \times 0.35) + (S \times 0.30)$$

Where:
- **B** = Business Feasibility Score (0–100)
- **D** = Data Quality Score (0–100)  
- **S** = Model Signal Strength Score (Strong=90, Moderate=65, Weak=30)

If Step 3 has not been run, the index degrades gracefully to:
$$\text{Index} = (B \times 0.40) + (D \times 0.60)$$

---

## Supported Domains (Business Intelligence)

| Domain | Example Problems |
|---|---|
| 🏥 Healthcare & Clinical | Readmission risk, LOS prediction, mortality scoring |
| 🏭 Manufacturing & Maintenance | Equipment failure, predictive maintenance, defect detection |
| 👥 HR & Talent | Employee attrition, hiring propensity, performance prediction |
| 🚚 Logistics & Supply Chain | Transit duration, on-time delivery, route optimization |
| 📦 Retail & Inventory | Stockout forecasting, reorder quantity, demand planning |
| 🏦 Banking & Credit | Loan default, credit risk, fraud detection |
| 💻 SaaS & Subscriptions | Customer churn, MRR expansion, feature adoption |
| 🏠 Real Estate | Property price prediction, rental yield estimation |
| 🎓 Education & EdTech | Student dropout, grade prediction, course completion |

---

## Synthetic Dataset Generator

### Real Estate Dataset (Regression)
- **14 features**: Location_Area, Area_sqft, Price, Price_per_sqft, Property_Condition_Score, Bedrooms, Floor_Number, Total_Floors, Distance_to_Metro_km, Parking_Available, Lift_Available, Facing, Year_of_Sale, Quarter_of_Sale
- **Pricing Logic**: City-specific base rates (Mumbai ₹18K/sqft, Gurgaon ₹11K, Bangalore ₹9K) with location premiums

### Customer Churn Dataset (Classification)
- **65 features** across 9 categories: Profile, Tenure & Contract, Usage, Engagement, Support, Billing, Service Quality, Competition & Risk, Satisfaction & Loyalty
- **Target**: `Churn_Next_Month` (0/1) computed via 15-factor weighted scoring algorithm
- **Logical Consistency**: Students aged 18–24 with Basic accounts; correct India city→region mappings

---

## API Endpoints (FastAPI Backend)

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/analyze-business` | Analyze business problem feasibility |
| `POST` | `/api/analyze-data` | Run data health audit on uploaded file |
| `GET` | `/health` | Service health check |

Start API: `uvicorn main:app --reload` → Swagger UI at `http://localhost:8000/docs`

---

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit changes: `git commit -m "Add: your feature description"`
4. Push: `git push origin feature/your-feature-name`
5. Open a Pull Request

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

<div align="center">

**Built with ❤️ by Altaf Khan**

*NovaReality — AI Decisions before Data Science.*

</div>
