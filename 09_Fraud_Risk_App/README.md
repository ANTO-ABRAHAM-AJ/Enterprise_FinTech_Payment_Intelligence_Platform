# EFPIP Payment Risk Console

A Streamlit prototype of the corrected 16-feature fraud model: score a payment, get a decision and see the reasons behind it.

**Live app:** [efpip-fraud-risk.streamlit.app](https://efpip-fraud-risk.streamlit.app/)

<img src="images/console_high_risk.png" alt="Payment Risk Console scoring a transfer that empties the account: 100/100, hold for review, with SHAP risk drivers" width="85%">

*A transfer that moves the sender's whole balance into an account whose balance never changes, at 3 am: risk 100/100, held for review. The risk drivers add up from a 50 baseline to the score.*

## What it does

| Tab | What you can do |
| :--- | :--- |
| **Score a payment** | Enter a payment (type, amount, sender and receiver balances, day, hour, old-rule flag) or load a scenario. The model returns a risk score out of 100, a risk band (low, medium, high), a decision (**approve** or **hold for review**) with a recommended action, and the risk drivers behind the score (SHAP, in percentage points). |
| **Batch scoring** | Upload a CSV of up to 5,000 payments, or run the 12-payment sample batch. Each payment gets a score, a decision and its main driver; the summary shows how many payments and how much value would be held. Results download as CSV. |
| **Decision log** | Every payment scored in the session, with its case ID, score and decision. Downloadable. |
| **Model card** | Purpose, data, features, the leakage check, performance, the threshold trade-off and the limitations. |

## The model

- Same 16 features as the leakage sensitivity check (`04_Machine_Learning/notebooks/06B_Leakage_Sensitivity_Check.ipynb`); the 4 features that encoded a PaySim simulator artifact are removed.
- A compact retrain on raw (unscaled) features, using the same train/test split as Notebook 04, so the file is small enough to host. Built in `06C_Corrected_Model_SHAP_and_App_Package.ipynb`.
- Test-set results (also in `model/model_metadata.json`): 82.96% of fraud caught (1,363 of 1,643) at 79.85% precision, threshold 0.81.
- Headline project results for the corrected model: **78.47% precision, 84.97% recall** (Notebook 06B).

## Batch CSV format

`type, amount, sender_balance_before, receiver_balance_before, receiver_balance_after, day, hour, flagged_by_old_rule`

`type` is one of CASH_IN, CASH_OUT, DEBIT, PAYMENT, TRANSFER; `hour` is 1–24; `day` is 1–31; `flagged_by_old_rule` is 0 or 1. A template downloads from the app.

## Run it locally

```bash
cd 09_Fraud_Risk_App
pip install -r requirements.txt
streamlit run app.py
```

## Limits

This is a prototype on PaySim, a public dataset of simulated mobile-money payments. Scores show how the model behaves, not real-world fraud risk, and the model has not been validated on real payments.
