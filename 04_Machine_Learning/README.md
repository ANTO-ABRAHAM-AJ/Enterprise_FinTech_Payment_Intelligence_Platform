# 🤖 Phase 04 – Machine Learning

![Phase](https://img.shields.io/badge/Phase-04%20Machine%20Learning-blue)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Scikit--Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange)
![XGBoost](https://img.shields.io/badge/XGBoost-Fraud%20Detection-success)
![Champion Model](https://img.shields.io/badge/Champion%20Model-Random%20Forest-darkgreen)
![Explainable AI](https://img.shields.io/badge/Explainable%20AI-SHAP-purple)
![Dataset](https://img.shields.io/badge/Dataset-PaySim-red)
![Leakage Tested](https://img.shields.io/badge/Leakage%20Sensitivity-Tested-brightgreen)

---

# Enterprise FinTech Payment Intelligence Platform

## Overview

This phase builds, evaluates and demonstrates an end-to-end machine learning pipeline for payment fraud detection, as a prototype on simulated data.

Using the **PaySim financial transaction dataset**, the pipeline transforms engineered payment features into an explainable fraud detection system capable of identifying highly imbalanced fraudulent transactions while keeping false positives low.

The complete workflow includes feature engineering, data preprocessing, model training, model evaluation, explainable AI (SHAP), **a dedicated leakage-sensitivity check**, deployment preparation, and executive business recommendations.

---

# 🎯 Phase Objectives

The objectives of this phase are to:

- Develop production-quality machine learning datasets.
- Engineer meaningful fraud detection features.
- Prepare balanced datasets for supervised learning.
- Train multiple fraud detection models.
- Compare model performance using business-focused evaluation metrics.
- Interpret model decisions using SHAP Explainable AI.
- **Test the champion model for dataset-specific data leakage risk, and report performance transparently based on the result.**
- Package the winning model for deployment.
- Produce executive business recommendations for enterprise implementation.

---

# 📂 Folder Structure

```text
04_Machine_Learning/
│
├── datasets/            # generated locally by the notebooks — not stored on GitHub (too large)
│   ├── clean_ml_dataset.csv
│   ├── feature_engineered_dataset.csv
│   ├── X_train_smote.csv
│   ├── X_test.csv
│   ├── y_train_smote.csv
│   └── y_test.csv
│
├── images/
│
├── models/
│   ├── LogisticRegression_Model.pkl
│   ├── RandomForest_Model.pkl
│   ├── XGBoost_Model.pkl
│   ├── Champion_Fraud_Model.pkl
│   ├── Scaler.pkl
│   ├── Feature_List.pkl
│   └── model_metadata.json
│
├── outputs/
│
├── notebooks/
│   ├── 01_Data_Preparation.ipynb
│   ├── 02_Exploratory_Data_Analysis.ipynb
│   ├── 03_Feature_Engineering.ipynb
│   ├── 04_Data_Preprocessing.ipynb
│   ├── 05_Model_Training.ipynb
│   ├── 06_Model_Evaluation.ipynb
│   ├── 06B_Leakage_Sensitivity_Check.ipynb
│   ├── 07_Model_Deployment_Preparation.ipynb
│   ├── 08_Model_Explainability_SHAP.ipynb
│   ├── 09_Executive_Business_Recommendations.md
│   └── *_Results.md
│
└── README.md
```

---

# 🔄 Machine Learning Workflow

```text
Clean Dataset
      │
      ▼
Feature Engineering
      │
      ▼
Data Preprocessing
      │
      ▼
Train-Test Split
      │
      ▼
Feature Scaling
      │
      ▼
SMOTE Class Balancing
      │
      ▼
Model Training
      │
      ▼
Model Evaluation
      │
      ▼
Leakage Sensitivity Check
      │
      ▼
Champion Model Selection
      │
      ▼
SHAP Explainability
      │
      ▼
Deployment Preparation
      │
      ▼
Executive Business Recommendations
```

---

# 📘 Project Notebooks

| Notebook | Description |
|----------|-------------|
| 01 | Data Preparation |
| 02 | Exploratory Data Analysis |
| 03 | Feature Engineering |
| 04 | Data Preprocessing |
| 05 | Model Training |
| 06 | Model Evaluation |
| 06B | Leakage Sensitivity Check |
| 07 | Deployment Preparation |
| 08 | Model Explainability (SHAP) |
| 09 | Executive Business Recommendations |

Each notebook is accompanied by a detailed **Results.md** document containing observations, screenshots, business interpretations, and key deliverables.

---

# 🧠 Machine Learning Models

Three supervised learning models were implemented and compared.

- Logistic Regression
- Random Forest
- XGBoost

Each model was trained using the same balanced training dataset generated through SMOTE to ensure a fair comparison.

---

# 📊 Model Evaluation

Model performance was evaluated using multiple technical and business-focused metrics.

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- Confusion Matrix
- Precision-Recall Curve

The comparative analysis identified the most suitable model for enterprise deployment.

---

# ⚠️ Leakage Sensitivity Check

During review, four engineered features on the champion Random Forest model were identified as potentially encoding a known PaySim simulator artifact (fraudulent transactions in PaySim frequently show the origin account balance reset to 0 regardless of actual transaction amount — a simulator quirk, not a genuine fraud behavior pattern).

A dedicated sensitivity check (`06B_Leakage_Sensitivity_Check.ipynb`) retrained the identical model with these 4 features removed. The check confirmed a real, material effect, and the resulting numbers — rather than the original, higher figures — are reported as the defensible headline performance metrics throughout this phase's documentation. Full methodology and results are documented in `06_Model_Evaluation_Results.md`.

---

# 🏆 Champion Model

After evaluating all candidate models, **Random Forest** was selected as the production model because it provided the best balance between:

- Fraud Detection Rate
- Precision
- Recall
- F1 Score
- False Positive Reduction
- Operational Stability
- Production Readiness

This selection holds after the leakage sensitivity check — Random Forest remains the recommended model, with performance reported transparently based on the leakage-checked results.

The deployment package includes:

- Champion Fraud Model
- StandardScaler
- Feature List
- Model Metadata

---

# 🔍 Explainable AI (SHAP)

To improve model transparency, SHAP (SHapley Additive Explanations) was used to explain model predictions.

The explainability module includes:

- Global Feature Importance
- Local Transaction-Level Explanations
- Business Interpretation of Fraud Predictions

These insights help fraud analysts understand why transactions are classified as fraudulent and support enterprise audit and compliance requirements. SHAP's global feature importance output was, in fact, instrumental in identifying the features later confirmed as leakage-risk via the sensitivity check above — see `08_Model_Explainability_SHAP_Results.md` for details.

---

# 🚀 Deployment Demonstration

The original model was packaged into deployment artifacts (notebook 07).

Deployment assets include:

- Champion_Fraud_Model.pkl
- Scaler.pkl
- Feature_List.pkl
- model_metadata.json

> ⚠️ **Note:** these artifacts were saved from the **original 20-feature** Random Forest, before the leakage sensitivity check (`06B`). Its stored metrics (95.72% precision / 99.45% recall) are therefore the pre-check figures. A production release should retrain and re-save the model on the reduced feature set, whose honest performance is 78.47% precision / 84.97% recall.

> **Update:** the corrected 16-feature model (notebook `06C`) is packaged in `09_Fraud_Risk_App` and runs as a live demonstration at [efpip-fraud-risk.streamlit.app](https://efpip-fraud-risk.streamlit.app/). The notebook 07 artifacts are superseded; their scaler was also fitted on the full dataset rather than the training split.

A production version would serve the model behind an API (for example, FastAPI) and be validated on real transactions first.

---

# 💼 Business Value

If validated on real transactions, a solution like this could help organizations:

- Score transactions for fraud risk at payment time.
- Reduce financial losses caused by payment fraud.
- Minimize false positive transaction blocks.
- Improve customer payment experience.
- Support fraud analysts with explainable AI.
- Enable scalable fraud detection for enterprise payment platforms.

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- SHAP
- Matplotlib
- Joblib
- Jupyter Notebook

---

# 📦 Deliverables

This phase delivers:

- Feature Engineered Dataset
- Preprocessed Machine Learning Dataset
- Three Trained Machine Learning Models
- Champion Random Forest Model
- Performance Evaluation Reports
- **Leakage Sensitivity Check and Transparent Reporting**
- SHAP Explainability Analysis
- Deployment Artifacts
- Executive Business Recommendations

---

# ✅ Phase Status

**Status:** Completed

The Machine Learning phase successfully transformed engineered payment transaction data into an end-to-end fraud detection prototype through advanced feature engineering, supervised learning, explainable AI, a dedicated leakage-sensitivity check, deployment preparation, and executive business recommendations.

This phase serves as the core intelligence layer of the **Enterprise FinTech Payment Intelligence Platform**, providing an end-to-end workflow from data preparation to a deployed demonstration app — with performance figures reported transparently based on documented, tested methodology rather than unverified headline numbers.
