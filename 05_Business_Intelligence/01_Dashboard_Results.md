<div align="center">

  # 📊 Phase 05 – Business Intelligence (Power BI)

  ![Phase](https://img.shields.io/badge/Phase-05%20Business%20Intelligence-blue?style=for-the-badge)
  ![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)
  ![Tool](https://img.shields.io/badge/Tool-Power%20BI-yellow?style=for-the-badge&logo=powerbi&logoColor=white)
  ![Architecture](https://img.shields.io/badge/Architecture-Star%20Schema-orange?style=for-the-badge)
  ![Dashboards](https://img.shields.io/badge/Dashboards-3%20%2B%20Data%20Model-purple?style=for-the-badge)

</div>

<br>

# Enterprise FinTech Payment Intelligence Platform
## Phase 5 – Business Intelligence (Power BI) Dashboard Results

---

# 📈 1. Executive Dashboard

## 🎯 Business Objective
Provide an executive-level overview of payment performance, transaction volume, fraud activity, and operational KPIs to support strategic decision-making.

### 🖼️ Dashboard Preview
![Executive Dashboard](./images/bi_01_executive_dashboard.png)

### 📊 Key KPIs
- **Total Transactions**
- **Total Transaction Value**
- **Average Transaction Value**
- **Fraud Rate**
- **Fraud Transactions**
- **High Value Transactions**
- **Total Source Accounts**
- **Total Destination Accounts**

### 💡 Business Insights
- The platform processed over **6 million payment transactions**.
- Overall fraud rate remained extremely low at **0.13%**.
- `CASH_OUT` and `PAYMENT` transactions contributed the largest share of platform activity.
- Executive KPIs provide continuous visibility into platform health and fraud exposure.

### 💼 Business Value
Provides business leaders with a single operational overview for monitoring platform performance, transaction trends, and fraud risk.

---

# 🔍 2. Fraud Analytics Dashboard

## 🎯 Business Objective
Support fraud analysts by identifying fraud patterns, monitoring suspicious transactions, and prioritizing high-risk investigations.

### 🖼️ Dashboard Preview
![Fraud Analytics Dashboard](./images/bi_02_fraud_analytics_dashboard.png)

### 📊 Key KPIs
- **Fraud Transactions**
- **Fraud Amount**
- **High Value Fraud Transactions**
- **Global Fraud Rate**

### 💡 Business Insights
- Fraud activity is primarily concentrated in **CASH_OUT** and **TRANSFER** transactions.
- High-value transactions contribute disproportionately to overall fraud exposure.
- Fraud is spread almost evenly across the day (2,003–2,081 cases per period; 1,001–1,047 per period within each of the two fraud types, TRANSFER and CASH_OUT), but the fraud *rate* is not: night carries far fewer payments, so 4.62% of night payments are fraud, against 0.08–0.12% in the other periods. Night activity deserves closer monitoring.
- Interactive filtering enables rapid fraud investigation and operational analysis.

### 💼 Business Value
Enables fraud operations teams to quickly identify suspicious payment behavior and prioritize investigation efforts.

---

# 🤖 3. Explainable AI & Model Insights

## 🎯 Business Objective
Provide transparent machine learning insights by presenting the champion fraud detection model, feature importance, and explainable AI outputs.

### 🖼️ Dashboard Preview
![Explainable AI Dashboard](./images/bi_03_explainable_ai_dashboard.png)

*Dashboard figures reflect the corrected, leakage-checked model performance (see Model Performance below).*

### 🏆 Model Performance

⚠️ **Leakage Sensitivity Check Performed** — see `04_Machine_Learning/notebooks/06B_Leakage_Sensitivity_Check.ipynb` and `06_Model_Evaluation_Results.md` for full methodology. Two sets of numbers are reported here for transparency.

**Original (Full Feature Set):**
- **Champion Model:** Random Forest
- **Precision:** 95.72%
- **Recall:** 99.45%
- **ROC-AUC:** 99.88%

**After Leakage Check (4 balance-derived features removed):**
- **Champion Model:** Random Forest
- **Precision:** **78.47%**
- **Recall:** **84.97%**
- **ROC-AUC:** **99.23%**

A dedicated sensitivity check identified that `AmountToOriginBalanceRatio` and `OriginBalanceChange` (below) — along with `NewBalanceOrig` and `BalanceGap` — likely encode a known PaySim simulator artifact rather than genuine fraud behavior. Removing these 4 features and retraining confirmed a real, material performance change. **The 78.47% precision / 84.97% recall figures are reported as the more defensible, real-world estimate of this model's performance.**

### 💡 Key Insights
- **AmountToOriginBalanceRatio** and **OriginBalanceChange** were the most influential fraud indicators in the original model — both later identified as likely encoding a PaySim-specific simulator artifact (see Model Performance above).
- After the leakage check, the model relies primarily on `OldBalanceOrig`, transaction amount, transaction type (TRANSFER/CASH_OUT), and timing features (day/hour) — a more genuinely behavior-driven ranking.
- SHAP-based explainability was instrumental in surfacing this finding, improving both model transparency and the credibility of this project's reported results.
- Random Forest remains the recommended model after the leakage check, with performance now reported transparently rather than only the higher, less defensible number.

### 💼 Business Value
Improves stakeholder trust by providing interpretable AI predictions suitable for enterprise fraud detection systems — and by transparently reporting a leakage-sensitivity check rather than an unverified headline metric.

---

# 🏛️ 4. Enterprise Data Model

## 🎯 Business Objective
Build a scalable semantic model that supports interactive analytics while following enterprise Power BI best practices.

### 🖼️ Data Model Preview
![Enterprise Data Model](./images/bi_04_data_model.png)

### 📐 Star Schema Design

#### **Fact Table**
- `Fact_PaymentTransactions`

#### **Dimension Tables**
- `Dim_Time`
- `Dim_TransactionType`
- `Dim_SourceAccount`
- `Dim_DestinationAccount`
- `Dim_Fraud`

#### **Machine Learning Tables**
- `ML_Feature_Importance`
- `SHAP_Local_Explanation`

### 💡 Data Model Highlights
- Centralized Star Schema improves reporting performance.
- One-to-many relationships enable efficient filtering across dashboards.
- Machine Learning tables remain intentionally disconnected because they support Explainable AI visuals only.
- Clean semantic modeling improves scalability, maintainability, and dashboard performance.

### 💼 Business Value
Provides a robust enterprise-grade analytical foundation capable of supporting executive reporting, fraud analytics, and explainable AI within a unified Power BI solution.

---

# 🏆 Overall Business Outcome

The Business Intelligence solution integrates enterprise analytics, fraud monitoring, and explainable AI into a single interactive reporting platform:

- **Executives** monitor payment platform performance through KPI-driven dashboards.
- **Fraud Analysts** investigate suspicious transactions using operational analytics.
- **Machine Learning Insights** provide transparent and explainable fraud predictions, including a documented leakage-sensitivity check.
- **Star Schema Semantic Model** ensures scalable, maintainable, and high-performance reporting.

Together, these dashboards transform raw payment transaction data into actionable business intelligence, enabling faster, data-driven decision-making across executive, operational, and analytical teams.
