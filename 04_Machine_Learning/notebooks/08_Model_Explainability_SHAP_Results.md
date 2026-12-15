<div align="center">

  # 🔍 Model Explainability (SHAP) Results

  ![Phase](https://img.shields.io/badge/Phase-Machine_Learning-0078D4?style=for-the-badge)
  ![Pipeline](https://img.shields.io/badge/Pipeline-Model_Explainability-success?style=for-the-badge)

</div>

<br>

# Notebook 08 – Model Explainability (SHAP)

## 🎯 Objective

Interpret the predictions made by the champion Random Forest fraud detection model using SHAP (SHapley Additive exPlanations). Analyze both global feature importance and local transaction-level explanations to improve model transparency and business interpretability.

---

## ⚠️ Important Update: Leakage Sensitivity Check

The SHAP analysis below was generated using the **original, full-feature** Random Forest model (95.72% precision / 99.45% recall). A subsequent leakage-sensitivity check (see `06B_Leakage_Sensitivity_Check.ipynb` and the updated `06_Model_Evaluation_Results.md`) identified that 4 of the features this model relies on — `OriginBalanceChange`, `AmountToOriginBalanceRatio`, `NewBalanceOrig`, and `BalanceGap` — likely encode a known PaySim simulator artifact rather than genuine fraud behavior, and confirmed this materially affects performance (precision dropped to 78.47%, recall to 84.97%, when these features were removed and the model retrained).

**Practical implication for reading the SHAP results below:** the global feature importance ranking almost certainly reflects heavy reliance on these same artifact-risk features, since SHAP was run on the same full-feature model. The *methodology and interpretability value* of this SHAP analysis remain valid and well-executed — but the *specific features it highlights as most important* should be read with the same caution documented in Notebook 06, not taken as confirmed genuine fraud drivers without that context.

**Update:** this follow-up is now done in `06C_Corrected_Model_SHAP_and_App_Package.ipynb` (results: `06C_Corrected_Model_SHAP_and_App_Results.md`). On the corrected 16-feature model, the top features are `OldBalanceOrig`, `TransactionType_TRANSFER` and `Amount`. Use the 06C results, not the rankings below, when explaining the app model. SHAP shows how much each feature contributed to the model's score, not what causes fraud. The same model powers the live app at [efpip-fraud-risk.streamlit.app](https://efpip-fraud-risk.streamlit.app/).

---

## 🛠️ Key Activities

- Loaded the champion Random Forest model (original, full-feature version).
- Loaded the testing dataset.
- Generated SHAP values for prediction explanations.
- Analyzed global feature importance using SHAP.
- Explained an individual fraud prediction using a SHAP Waterfall plot.
- Identified the strongest contributors influencing fraud detection.

---

## 📊 Results

### 1. Global SHAP Feature Importance
![Global SHAP Feature Importance](../images/shap_01_global_feature_importance.png)

The global SHAP analysis ranks the most influential features across the entire dataset. Features related to transaction amount and balance movements contribute most significantly to fraud prediction — consistent with the Random Forest built-in feature importance ranking in Notebook 06, and therefore subject to the same leakage caveat described above.

---

### 2. Local Transaction Explanation
![Local SHAP Waterfall Explanation](../images/shap_02_local_transaction_explanation.png)

A SHAP Waterfall plot was generated for an individual fraudulent transaction, illustrating how each feature increased or decreased the predicted fraud risk. This provides transparency into the model's decision-making process, though — per the caveat above — some of the highlighted contributing features may be reflecting the PaySim balance artifact rather than purely genuine fraud behavior for this specific transaction.

---

## 🧠 Business Insights

- SHAP improves model transparency by explaining individual fraud predictions.
- Global SHAP analysis identifies the strongest fraud indicators used by the (full-feature) model — several of which were later confirmed, via a dedicated sensitivity check, to carry a PaySim-specific artifact risk.
- Local SHAP explanations demonstrate why a specific transaction was classified as fraudulent.
- Explainable AI increases stakeholder confidence and supports fraud investigation teams — and, in this case, was instrumental in surfacing feature importance patterns that prompted the leakage investigation in the first place.
- SHAP explanations enable analysts to validate predictions before taking business actions, though validating the underlying features themselves (as done here) is an equally important part of trustworthy explainability.

---

## 📦 Deliverables

- Global SHAP Feature Importance Visualization
- Local Transaction SHAP Waterfall Explanation
- Business Interpretation of Model Decisions
- Explainable AI Documentation
- Leakage-risk caveat documented and cross-referenced with Notebook 06's sensitivity check

---

## ⏭️ Suggested Follow-Up (Not Yet Completed)

Re-run SHAP global and local explanations on the leakage-checked (reduced-feature) Random Forest model, to confirm whether the explainability story — which features drive fraud predictions, and why — holds consistent once the artifact-risk features are removed.
