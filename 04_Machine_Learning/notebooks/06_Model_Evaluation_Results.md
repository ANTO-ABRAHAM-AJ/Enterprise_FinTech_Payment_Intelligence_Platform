<div align="center">

  # 🏆 Model Evaluation Results

  ![Phase](https://img.shields.io/badge/Phase-Machine_Learning-0078D4?style=for-the-badge)
  ![Pipeline](https://img.shields.io/badge/Pipeline-Model_Evaluation-success?style=for-the-badge)

</div>

<br>

# Notebook 06 – Model Evaluation Results

## 🎯 Objective

Evaluate Logistic Regression, Random Forest, and XGBoost models using multiple classification metrics, compare their predictive performance, and identify the best model for enterprise fraud detection.

---

## 📥 Dataset Used

Testing Dataset (Original Distribution)

- Samples: **1,272,524**
- Features: **20**
- Class Distribution: Original (Highly Imbalanced)

### 🔍 Dataset Loading
![Dataset Loading](../images/me_01_dataset_loading.png)

**Observations:**
- Successfully loaded testing dataset.
- Restored all trained machine learning models.
- Predictions and probability scores generated successfully.
- Evaluation performed on untouched testing data.

---

# 📈 Model 1 – Logistic Regression

## 📊 Performance Metrics
![Logistic Regression Metrics](../images/me_02_logistic_metrics.png)

| Metric | Value |
|---------|------:|
| Accuracy | 96.68% |
| Precision | 3.67% |
| Recall | 97.93% |
| F1 Score | 7.08% |
| ROC AUC | 99.59% |

### 📉 Evaluation Charts
![Logistic Charts](../images/me_03_logistic_charts.png)

### 🧠 Business Interpretation
- Excellent fraud recall.
- Detects almost every fraud transaction.
- Generates many false positives.
- Suitable as a high-recall baseline model.

---

# 🌲 Model 2 – Random Forest

## 📊 Performance Metrics
![Random Forest Metrics](../images/me_04_randomforest_metrics.png)

⚠️ **Leakage Sensitivity Check Performed** — see `06B_Leakage_Sensitivity_Check.ipynb` for full methodology. Two sets of numbers are reported below for transparency.

### Original (Full Feature Set — includes balance-derived features)

| Metric | Value |
|---------|------:|
| Accuracy | 99.99% |
| Precision | 95.72% |
| Recall | 99.45% |
| F1 Score | 97.55% |
| ROC AUC | 99.88% |

### After Leakage Check (4 balance-derived features removed)

| Metric | Value |
|---------|------:|
| Accuracy | 99.95% |
| Precision | **78.47%** |
| Recall | **84.97%** |
| F1 Score | 81.59% |
| ROC AUC | 99.23% |

### 🔍 Why Two Sets of Numbers

During review, four engineered features (`OriginBalanceChange`, `AmountToOriginBalanceRatio`, `NewBalanceOrig`, `BalanceGap`) were identified as potentially encoding a known PaySim simulator artifact: fraudulent transactions in PaySim frequently show `newbalanceOrig` recorded as 0 regardless of the actual transaction amount — a quirk of how the simulator generates fraud cases, not a genuine real-world fraud behavior pattern.

A dedicated sensitivity check was performed: the identical Random Forest (same hyperparameters, same train/test split) was retrained with these 4 features removed. Precision dropped by 17.25 percentage points and recall dropped by 14.48 points — confirming these features were carrying real, material signal likely tied to the artifact.

**The 78.47% precision / 84.97% recall numbers are reported as the more defensible, real-world estimate of this model's performance.** ROC AUC remained strong (99.23%, down only 0.65 points from 99.88%), indicating the model retains strong overall discriminative power even without the suspect features.

### 📉 Evaluation Charts
![Random Forest Charts](../images/me_05_randomforest_charts.png)

*(Confusion matrix for the reduced-feature model available in `06B_Leakage_Sensitivity_Check.ipynb`.)*

### 🧠 Business Interpretation
- Strong precision and recall even after removing artifact-risk features.
- A meaningful gap exists between the two versions — reported transparently rather than only presenting the higher, less defensible number.
- Strong production-ready fraud detection candidate, with the caveat that real-world deployment would need validation against genuine (non-simulated) transaction data before full trust in these exact figures.

---

# 🚀 Model 3 – XGBoost

## 📊 Performance Metrics
![XGBoost Metrics](../images/me_06_xgboost_metrics.png)

| Metric | Value |
|---------|------:|
| Accuracy | 99.99% |
| Precision | 92.91% |
| Recall | **99.76%** |
| F1 Score | 96.21% |
| ROC AUC | **99.99%** |

### 📉 Evaluation Charts
![XGBoost Charts](../images/me_07_xgboost_charts.png)

### 🧠 Business Interpretation
- Outstanding fraud detection capability.
- Highest ROC AUC among all models.
- Extremely strong recall.
- Suitable for enterprise-scale fraud detection.

*Note: XGBoost has not yet undergone the same leakage-sensitivity check as Random Forest. Its 92.91%/99.76% figures may be subject to the same PaySim balance-artifact effect and should be treated with the same caution until similarly tested.*

---

# 📊 Model Comparison

## 📋 Comparative Results
![Model Comparison](../images/me_08_model_comparison.png)

| Model | Accuracy | Precision | Recall | F1 Score | ROC AUC |
|--------|---------:|----------:|--------:|---------:|--------:|
| Logistic Regression | 96.68% | 3.67% | 97.93% | 7.08% | 99.59% |
| Random Forest (Original) | 99.99% | 95.72% | 99.45% | **97.55%** | 99.88% |
| Random Forest (After Leakage Check) | 99.95% | 78.47% | 84.97% | 81.59% | 99.23% |
| XGBoost (not yet leakage-tested) | 99.99% | 92.91% | **99.76%** | 96.21% | **99.99%** |

---

# 🔍 Feature Importance Analysis

![Feature Importance](../images/me_09_feature_importance.png)

## 💡 Key Fraud Indicators — Original Ranking (Full Feature Set)

Top predictive variables included:
- Original Balance Change
- Amount-to-Origin Balance Ratio
- New Balance Origin
- Transaction Amount
- High Value Transaction
- Balance Gap

These variables were later identified as likely encoding a PaySim simulator artifact (see Leakage Sensitivity Check above).

## 💡 Key Fraud Indicators — After Leakage Check (Reduced Feature Set)

With the 4 suspect features removed, the model relies on:
1. OldBalanceOrig
2. Amount
3. TransactionType_TRANSFER
4. DestinationBalanceChange
5. DayNumber
6. HourOfSimulation
7. HighValueTransaction
8. NewBalanceDest
9. TransactionType_CASH_OUT
10. TransactionType_PAYMENT

**Key Insight:** The reduced-model ranking shows the model leaning on genuine behavioral signals — transaction type, timing (day/hour), and value thresholds — not solely balance artifacts. `OldBalanceOrig` remains the top feature and is worth continued scrutiny, but the presence of transaction-type and timing features in the top 10 indicates real learned fraud patterns beyond the artifact alone.

---

# 🏆 Final Model Recommendation

**Recommended Production Model:** Random Forest

### ⭐ Why Random Forest?
- Strong F1 Score even after the leakage-sensitivity correction (**81.59%**)
- Precision (**78.47%**) and Recall (**84.97%**) remain strong for a 0.13%-prevalence fraud detection task
- Near-unchanged ROC AUC (**99.23%**) demonstrates robust discriminative power independent of the artifact-risk features
- Transparent leakage testing performed and documented — a stronger, more defensible claim than an unverified headline number
- Stable ensemble model, well-suited for enterprise deployment

---

# 📝 Notebook Summary

### ✅ Completed Tasks
- Loaded trained machine learning models.
- Evaluated three fraud detection algorithms.
- Generated Confusion Matrix, ROC Curve, and Precision–Recall Curve.
- Compared all model performance metrics.
- Identified key fraud-driving features.
- **Performed a dedicated leakage-sensitivity check on the Random Forest champion model, confirming and quantifying the impact of 4 PaySim-artifact-risk features.**
- Selected Random Forest as the recommended production model, reporting the leakage-checked (78.47% precision / 84.97% recall) figures as the defensible headline result.

---

## ⏭️ Next Step

Proceed to **Notebook 07 – Model Deployment Preparation**, where the selected Random Forest model will be packaged and prepared for enterprise deployment.

*(Optional follow-up: apply the same leakage-sensitivity check to XGBoost for full consistency, since it was not yet tested at the time of this update.)*
