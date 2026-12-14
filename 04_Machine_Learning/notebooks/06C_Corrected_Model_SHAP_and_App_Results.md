# Notebook 06C – Corrected Model: SHAP and App Package (Results)

## Why this notebook exists
Notebook 06B showed that 4 features encoded a PaySim simulator artifact. The earlier SHAP analysis (Notebook 08) and deployment package (Notebook 07) used the original 20-feature model. This notebook re-runs SHAP and builds the deployment package on the corrected 16-feature model.

## Compact app model on the test set
| Metric | Value |
|---|---|
| Precision | 0.7985 |
| Recall | 0.8296 |
| F1_Score | 0.8137 |
| ROC_AUC | 0.9977 |
| PR_AUC | 0.8798 |
| Decision threshold | 0.8074 |

Headline project figures remain the 06B corrected model: 78.47% precision, 84.97% recall.

## SHAP on the corrected model: top 5 features
| Feature | Mean abs SHAP |
|---|---|
| OldBalanceOrig | 0.1211 |
| TransactionType_TRANSFER | 0.0792 |
| Amount | 0.0644 |
| DestinationBalanceChange | 0.0564 |
| TransactionType_CASH_OUT | 0.0539 |

![Global SHAP](../images/shap_corrected_01_global_feature_importance.png)
![Local SHAP](../images/shap_corrected_02_local_transaction_explanation.png)

## Deliverables
- `models/Fraud_Model_App_16f.pkl`, `models/app_model_metadata.json`
- `09_Fraud_Risk_App/` (Streamlit app, model, metadata, requirements)