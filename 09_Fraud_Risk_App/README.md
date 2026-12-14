# 🛡️ EFPIP Fraud Risk Scorer

An interactive Streamlit app that scores a single payment for fraud risk and explains the score with SHAP.

**Live app:** [efpip-fraud-risk.streamlit.app](https://efpip-fraud-risk.streamlit.app/)

## What it does

1. You enter a transaction: type, amount, sender and receiver balances, day and hour.
2. The corrected 16-feature Random Forest returns a **fraud risk score** and a decision: **approve** or **send for review**.
3. A SHAP waterfall shows **which factors raised or lowered the risk** for that one transaction.

## The model

- Same 16 features as the leakage sensitivity check (`04_Machine_Learning/notebooks/06B_Leakage_Sensitivity_Check.ipynb`); the 4 features that encoded a PaySim simulator artifact are removed.
- A compact retrain on raw (unscaled) features, using the same train/test split as Notebook 04, so the file is small enough to host. Built in `06C_Corrected_Model_SHAP_and_App_Package.ipynb`.
- Its test-set results are shown at the top of the app and saved in `model/model_metadata.json`.
- Headline project results for the corrected model: **78.47% precision, 84.97% recall** (Notebook 06B).

## Run it locally

```bash
cd 09_Fraud_Risk_App
pip install -r requirements.txt
streamlit run app.py
```

## Limits

PaySim is a public dataset of simulated mobile-money payments. Scores show how the model behaves, not real-world fraud risk.
