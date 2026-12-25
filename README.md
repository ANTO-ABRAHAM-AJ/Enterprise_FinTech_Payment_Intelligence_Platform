<a id="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/banner-light.svg">
  <img alt="Enterprise FinTech Payment Intelligence Platform: 6.36 million payments, 8,213 frauds, 1 in every 775 transactions." src="docs/assets/banner-dark.svg" width="100%">
</picture>

<p align="center">
  <img src="https://img.shields.io/badge/SQL%20Server-star%20schema-1E3A8A?style=for-the-badge&labelColor=0A1022" alt="SQL Server">
  <img src="https://img.shields.io/badge/Python-scikit--learn%20·%20XGBoost-2563EB?style=for-the-badge&logo=python&logoColor=white&labelColor=0A1022" alt="Python">
  <img src="https://img.shields.io/badge/SHAP-explainable%20AI-E11D48?style=for-the-badge&labelColor=0A1022" alt="SHAP">
  <img src="https://img.shields.io/badge/Power%20BI-3%20dashboards-F2C811?style=for-the-badge&labelColor=0A1022" alt="Power BI">
  <img src="https://img.shields.io/badge/Product-analytics-059669?style=for-the-badge&labelColor=0A1022" alt="Product analytics">
</p>

<p align="center">
  <a href="https://efpip-fraud-risk.streamlit.app/"><img src="https://img.shields.io/badge/Live%20app-Payment%20Risk%20Console-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white&labelColor=0A1022" alt="Live app: Payment Risk Console"></a>
</p>

<p align="center">
  <a href="#the-problem"><b>Problem</b></a> ·
  <a href="#what-the-data-says"><b>Findings</b></a> ·
  <a href="#the-dashboards"><b>Dashboards</b></a> ·
  <a href="#the-honest-model"><b>The model</b></a> ·
  <a href="#how-it-works"><b>How it works</b></a> ·
  <a href="#phase-guide"><b>Phases</b></a> ·
  <a href="#what-to-do-about-it"><b>Recommendations</b></a>
</p>

An end-to-end payment-fraud intelligence platform on the **PaySim** mobile-money dataset. It loads 6.36 million
transactions into a **SQL Server star schema**, investigates them with SQL, trains and **explains** a fraud model
with SHAP, monitors everything in **Power BI**, and turns the results into **product decisions** a payments
company could act on.

**Try it live:** the [Payment Risk Console](https://efpip-fraud-risk.streamlit.app/) scores a single payment or a CSV batch with the corrected
16-feature model, gives an approve or hold-for-review decision, and uses SHAP to show which factors raised or lowered the risk.

<a href="https://efpip-fraud-risk.streamlit.app/"><img src="09_Fraud_Risk_App/images/console_high_risk.png" alt="Payment Risk Console: a high-risk transfer held for review, with SHAP risk drivers" width="80%"></a>

### ▶ Watch it working

Two short narrated videos: the Power BI dashboards and the live app, explained click by click.

<table>
<tr>
<td width="50%"><a href="https://anto-abraham.vercel.app/efpip-walkthrough.mp4"><img src="docs/assets/video-powerbi.jpg" alt="Play the Power BI walkthrough video (2:25)" width="100%"></a><br><b>Power BI walkthrough</b> · filters, fraud patterns and the explainable-AI page</td>
<td width="50%"><a href="https://anto-abraham.vercel.app/efpip-app-demo.mp4"><img src="docs/assets/video-app.jpg" alt="Play the Payment Risk Console demo video (2:23)" width="100%"></a><br><b>Payment Risk Console demo</b> · a safe and a risky payment, batch scoring, decision log and model card</td>
</tr>
</table>


<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/kpis-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/kpis-light.svg">
  <img alt="Headline results: 6.36M simulated payments analyzed; 0.13% fraud rate; 12.06B lost to fraud (simulated units); the dataset's baseline rule caught 16 of 8,213 frauds; the Random Forest catches 85.0% of frauds with 78.5% precision after a leakage check." src="docs/assets/kpis-dark.svg" width="100%">
</picture>

---

## The problem

Fraud is rare (**1 payment in 775**) but expensive: **12.06 billion** in value, an average of **1.46 million**
per fraudulent payment. The dataset's baseline rule flagged only **16 of 8,213** frauds. A payments company
needs to know where fraud happens, catch it without blocking good customers, explain each decision to an analyst,
and choose which protections to build first.

<sub>📘 Business problem, stakeholders, KPIs and scope: [`00_Business_Context`](00_Business_Context)</sub>

---

## What the data says

| | Finding | Evidence |
|:-:|---|---|
| 🎯 | **All fraud sits in two transaction types.** TRANSFER and CASH_OUT carry 100% of the 8,213 frauds (49.9% and 50.1%). PAYMENT, CASH_IN and DEBIT have none. | [SQL fraud analytics](02_SQL_Analytics/03_Fraud_Analytics_Results.md) |
| 🚨 | **The existing rule is almost blind.** It flagged 16 frauds and missed 8,197, so a model-based layer is needed. | [SQL fraud analytics](02_SQL_Analytics/03_Fraud_Analytics_Results.md) |
| 💰 | **Fraud is high-value.** Average fraud is 1.46 million; the largest frauds reach 10 million each. | [SQL fraud analytics](02_SQL_Analytics/03_Fraud_Analytics_Results.md) |
| 🕒 | **Fraud has no quiet hour.** It is spread across morning, afternoon, evening and night, so monitoring must run around the clock. | [SQL fraud analytics](02_SQL_Analytics/03_Fraud_Analytics_Results.md) |
| 🌲 | **A Random Forest catches 85% of frauds**, with 78.5% of its alerts being real fraud, after removing features that leaked the answer. | [Model evaluation](04_Machine_Learning/notebooks/06_Model_Evaluation_Results.md) |

---

## The dashboards

<a href="05_Business_Intelligence"><img src="docs/assets/dashboard-fraud.png" alt="Fraud Analytics dashboard in Power BI" width="100%"></a>

<table>
<tr>
<td width="50%" valign="top"><img src="05_Business_Intelligence/images/bi_01_executive_dashboard.png" alt="Executive dashboard"><br><b>📊 Executive dashboard</b>: volume, value, fraud rate and transaction mix</td>
<td width="50%" valign="top"><img src="docs/assets/dashboard-xai.png" alt="Explainable AI dashboard"><br><b>🤖 Explainable AI</b>: champion model, feature importance and a transaction-level SHAP explanation</td>
</tr>
</table>

<details>
<summary><b>See the semantic model</b></summary>
<br>
<img src="05_Business_Intelligence/images/bi_04_data_model.png" alt="Power BI star schema: Fact_PaymentTransactions with five dimensions, plus two disconnected ML tables" width="100%">

One fact table (`Fact_PaymentTransactions`) and five dimensions (`Dim_Time`, `Dim_TransactionType`,
`Dim_SourceAccount`, `Dim_DestinationAccount`, `Dim_Fraud`). The two ML tables (`ML_Feature_Importance`,
`SHAP_Local_Explanation`) are deliberately disconnected: they feed the Explainable AI page only.
DAX measures are documented in [`02_DAX_Measures.md`](05_Business_Intelligence/02_DAX_Measures.md).

</details>

<sub>📦 The `.pbix` is about 708 MB, above GitHub's limit: [download it from Google Drive](https://drive.google.com/file/d/1MeUryk1bEgd_CHA-U2VRmOkkmbXKUP_p/view?usp=sharing) · results: [`01_Dashboard_Results.md`](05_Business_Intelligence/01_Dashboard_Results.md)</sub>

---

## The honest model

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/leakage-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/leakage-light.svg">
  <img alt="Random Forest before and after the leakage check: precision 95.7% to 78.5%, recall 99.5% to 85.0%, F1 97.6% to 81.6%, ROC-AUC 99.9% to 99.2%." src="docs/assets/leakage-dark.svg" width="100%">
</picture>

The first Random Forest looked almost perfect. **SHAP** showed it leaned on four balance features
(`OriginBalanceChange`, `AmountToOriginBalanceRatio`, `NewBalanceOrig`, `BalanceGap`). SHAP only showed that reliance; checking
those features showed why. In PaySim, a fraudulent account's balance is often reset to zero whatever the amount: a quirk of the
simulator, not real fraud behavior. The features carried that artifact, so they gave the answer away (leakage).
Retraining without those features cost **17 points of precision** and **14 points of recall**, and those lower
numbers are the ones this project reports.

| Model | Precision | Recall | F1 | ROC-AUC | Note |
|---|---:|---:|---:|---:|---|
| Logistic Regression | 3.67% | 97.93% | 7.08% | 99.59% | Baseline; far too many false alarms |
| Random Forest (original) | 95.72% | 99.45% | 97.55% | 99.88% | Inflated by the simulator artifact |
| **Random Forest (after leakage check)** | **78.47%** | **84.97%** | **81.59%** | **99.23%** | **Champion, reported** |
| XGBoost | 92.91% | 99.76% | 96.21% | 99.99% | Not yet leakage-tested |

<details>
<summary><b>See the SHAP explanation</b></summary>
<br>
<img src="04_Machine_Learning/images/shap_01_global_feature_importance.png" alt="SHAP global feature importance" width="70%">

Global importance from the original model: the top three features are the ones the leakage check removed.

Re-run on the corrected 16-feature model ([`06C`](04_Machine_Learning/notebooks/06C_Corrected_Model_SHAP_and_App_Results.md)),
the sender's starting balance, transfer type and amount lead instead:

<img src="04_Machine_Learning/images/shap_corrected_01_global_feature_importance.png" alt="SHAP global feature importance, corrected 16-feature model" width="70%">
Full write-up: [`08_Model_Explainability_SHAP_Results.md`](04_Machine_Learning/notebooks/08_Model_Explainability_SHAP_Results.md) ·
method: [`06B_Leakage_Sensitivity_Check.ipynb`](04_Machine_Learning/notebooks/06B_Leakage_Sensitivity_Check.ipynb)

</details>

---

## How it works

```mermaid
flowchart LR
    A["💾 PaySim<br/>6.36M payments"] --> B[("🗄️ SQL Server<br/>Kimball star schema")]
    B --> C["🔎 SQL analytics<br/>+ advanced SQL"]
    B --> D["🌲 Machine learning<br/>SMOTE · 3 models"]
    D --> E["🧠 SHAP<br/>explanations"]
    C --> F["📊 Power BI<br/>3 dashboards"]
    E --> F
    E --> I["🛡️ Streamlit<br/>fraud-risk app"]
    F --> G["🧭 Product analytics<br/>+ 8 case studies"]
    G --> H(["✅ Business<br/>decisions"])

    classDef data fill:#101830,stroke:#60A5FA,color:#EEF2FF
    classDef ml fill:#2A1220,stroke:#FB7185,color:#EEF2FF
    classDef bi fill:#2B2410,stroke:#FBBF24,color:#EEF2FF
    classDef out fill:#0E2A22,stroke:#34D399,color:#EEF2FF
    class A,B,C data
    class D,E,I ml
    class F bi
    class G,H out
```

| Stage | What happens | Built with |
|---|---|---|
| **Engineer** | Ingest, validate and clean PaySim; staging; a star schema with row counts reconciled from raw to fact | SQL Server, T-SQL, Excel |
| **Analyse** | Payment, account, fraud and money-flow analytics; query optimization | T-SQL |
| **Scale** | Views, stored procedures, functions, window functions, CTEs, CROSS APPLY | T-SQL |
| **Predict** | Feature engineering, SMOTE, three models, evaluation, a leakage sensitivity check | Python, pandas, scikit-learn, XGBoost |
| **Explain** | Global and transaction-level explanations of the champion model | SHAP |
| **Serve** | A live app that scores one payment and explains it, built on the corrected model | Streamlit, SHAP |
| **Show** | Executive, fraud and Explainable AI dashboards on a star-schema model | Power BI, DAX |
| **Decide** | North Star metric, KPI tree, recommendations, prioritization, experiment design, case studies | Product analytics |

---

## Phase guide

| | Phase | What it delivers | Start here |
|:-:|---|---|---|
| 🧭 | **00** Business context | Problem, objectives, stakeholders, payment domain, KPIs, scope, timeline | [Executive summary](00_Business_Context/00_Executive_Summary.md) |
| 🏗️ | **01** Data engineering | Ingestion, cleaning, staging, star schema, ER diagram, data dictionary | [README](01_Data_Engineering) |
| 🔎 | **02** SQL analytics | Payment, account, fraud and money-flow analysis; query optimization | [Fraud analytics](02_SQL_Analytics/03_Fraud_Analytics_Results.md) |
| ⚙️ | **03** Advanced SQL | Views, stored procedures, user-defined functions, advanced demos | [README](03_Advanced_SQL) |
| 🌲 | **04** Machine learning | Data prep to SHAP, the leakage check, and the corrected model behind the app | [Model evaluation](04_Machine_Learning/notebooks/06_Model_Evaluation_Results.md) |
| 📊 | **05** Business intelligence | Three Power BI dashboards and the DAX measures behind them | [Dashboard results](05_Business_Intelligence/01_Dashboard_Results.md) |
| 🧭 | **06** Product analytics | North Star, KPI tree, recommendations, prioritization, experiment, impact | [README](06_Product_Analytics) |
| 💼 | **07** Business case studies | Eight fraud investigations from question to recommendation | [README](07_Business_Case_Studies) |
| 🛡️ | **09** Fraud risk app | Streamlit risk console: score one payment or a batch, approve or hold, SHAP reasons | [Live app](https://efpip-fraud-risk.streamlit.app/) · [README](09_Fraud_Risk_App) |

<details>
<summary><b>The eight case studies</b></summary>
<br>

| | Case study | | Case study |
|:-:|---|:-:|---|
| 📈 | [Fraud spike investigation](07_Business_Case_Studies/01_Fraud_Spike_Investigation.md) | 🔥 | [Fraud hotspot detection](07_Business_Case_Studies/05_Fraud_Hotspot_Detection.md) |
| 🏆 | [Top fraud contributors](07_Business_Case_Studies/02_Top_Fraud_Contributors.md) | 👥 | [Customer activity segmentation](07_Business_Case_Studies/06_Customer_Activity_Segmentation.md) |
| 💎 | [Suspicious high-value accounts](07_Business_Case_Studies/03_Suspicious_High_Value_Accounts.md) | 📉 | [Running fraud amount](07_Business_Case_Studies/07_Running_Fraud_Amount_Analysis.md) |
| ⚡ | [Transaction velocity](07_Business_Case_Studies/04_Transaction_Velocity_Analysis.md) | 🏷️ | [Transaction type risk ranking](07_Business_Case_Studies/08_Transaction_Type_Risk_Ranking.md) |

Each one follows: business problem → SQL investigation → ML insight → product view → root cause →
recommendation → business impact.

</details>

---

## What to do about it

| | Recommendation | Impact | Effort |
|:-:|---|:-:|:-:|
| 🛡️ | **Monitor high-value transactions**, starting with TRANSFER and CASH_OUT, where all fraud occurs | High | Low |
| 🌲 | **Score every payment with the Random Forest**, alongside business rules, since the rule alone caught 16 frauds | High | High |
| ⚖️ | **Verify by risk level**: standard processing for low risk, extra monitoring for medium, identity check or manual review for high | High | Medium |
| 📊 | **Give operations live fraud dashboards** for trends, hotspots and high-risk patterns | High | Medium |
| 🔍 | **Watch high-risk accounts** with unusual frequency or value | Medium | Low |

<details>
<summary><b>How the risk-based verification would be tested</b></summary>
<br>

A conceptual A/B test: the **control** keeps today's verification; the **treatment** routes payments by
estimated risk. Primary metrics: fraud rate, fraud amount and high-value fraud transactions. Secondary: total
fraud transactions, value at risk and share of high-risk payments reviewed. It stays conceptual because PaySim
has no approval outcomes or customer-experience data.
Full design: [`07_Experiment_Design.md`](06_Product_Analytics/07_Experiment_Design.md)

</details>

---

## Built with

<p>
  <img src="https://img.shields.io/badge/Microsoft%20SQL%20Server-T--SQL-1E3A8A?style=flat-square" alt="SQL Server">
  <img src="https://img.shields.io/badge/SSMS-tooling-1E3A8A?style=flat-square" alt="SSMS">
  <img src="https://img.shields.io/badge/Python-3-2563EB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/pandas-data-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas">
  <img src="https://img.shields.io/badge/NumPy-arrays-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/scikit--learn-models-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/XGBoost-boosting-337AB7?style=flat-square" alt="XGBoost">
  <img src="https://img.shields.io/badge/SHAP-explainability-E11D48?style=flat-square" alt="SHAP">
  <img src="https://img.shields.io/badge/Jupyter-notebooks-F37626?style=flat-square&logo=jupyter&logoColor=white" alt="Jupyter">
  <img src="https://img.shields.io/badge/Power%20BI-DAX-F2C811?style=flat-square" alt="Power BI">
  <img src="https://img.shields.io/badge/Excel-exploration-217346?style=flat-square" alt="Excel">
</p>

---

<details>
<summary><b>📊 Dataset</b></summary>
<br>

[PaySim](https://www.kaggle.com/datasets/ealaxi/paysim1) is a synthetic mobile-money dataset: about 6.36 million
transactions over about 30 simulated days (one step per hour), five transaction types, account balances and an
`isFraud` label (0 legitimate, 1 fraud). The raw and intermediate datasets are not committed because of their
size; the notebooks rebuild every analytical dataset from the source file.

</details>

<details>
<summary><b>⚠️ Limitations</b></summary>
<br>

PaySim is synthetic, so this is not a production payment system. It has no real identities, gateway responses,
authorization outcomes, chargebacks, refunds, retention or satisfaction data, device fingerprints, IP or
geographic data. Metrics such as authorization rate, chargeback rate or customer lifetime value are out of scope.
The project also found and reported a dataset-specific risk: four engineered features encoded a simulator artifact
(see [The honest model](#the-honest-model)). Reported model performance reflects that finding.

</details>

<details>
<summary><b>🔮 Future work</b></summary>
<br>

- **Real time:** Kafka and Spark Streaming for live scoring.
- **Production:** a FastAPI scoring service on cloud infrastructure.
- **Richer fraud signals:** device fingerprinting, geolocation, behavioural and graph-based detection.
- **MLOps:** automated retraining, drift detection and monitoring.
- **Validation:** run the same leakage check on XGBoost, and test on real (non-simulated) transactions.

</details>

<details>
<summary><b>📁 Repository structure</b></summary>

```text
Enterprise_FinTech_Payment_Intelligence_Platform
├── 00_Business_Context        problem, objectives, stakeholders, domain, KPIs, scope, timeline
├── 01_Data_Engineering        dataset notes, SQL scripts, star schema, ER diagram, data dictionary, Excel
├── 02_SQL_Analytics           six analyses, each with its SQL file and a results write-up
├── 03_Advanced_SQL            views, stored procedures, functions, advanced demos
├── 04_Machine_Learning        notebooks, results, models, charts
├── 05_Business_Intelligence   dashboard results, DAX measures, screenshots
├── 06_Product_Analytics       North Star, KPI tree, metrics, recommendations, prioritization, experiment
├── 07_Business_Case_Studies   eight fraud investigations
├── 08_Presentation            presentation material (planned)
├── 09_Fraud_Risk_App          Streamlit fraud-risk app, its model and settings
└── docs                       front-page graphics and the script that builds them
```

</details>

---

<div align="center">

**Built by [Anto Abraham A J](https://github.com/ANTO-ABRAHAM-AJ)**

<sub>Released under the [MIT License](LICENSE)</sub>

<sub>Data: PaySim synthetic mobile-money transactions · Results are from a simulated dataset, not a live payment system</sub>

<sub>[Back to top ↑](#top)</sub>

</div>
